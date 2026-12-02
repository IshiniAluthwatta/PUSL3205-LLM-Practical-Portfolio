"""Lab 06 Part D: local OAuth and confirmed Calendar event operations."""
import json
import os
import re
from datetime import datetime, time, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

SCOPES = ["https://www.googleapis.com/auth/calendar.events"]
try:
    SRI_LANKA_TZ = ZoneInfo("Asia/Colombo")
except ZoneInfoNotFoundError:
    # Windows may lack tzdata; UTC+05:30 is appropriate for current lab dates.
    SRI_LANKA_TZ = timezone(timedelta(hours=5, minutes=30))

BASE_DIR = Path(__file__).resolve().parent
TOKEN_FILE = BASE_DIR / "token.json"
CREDENTIALS_FILE = BASE_DIR / "credentials.json"
CALENDAR_ID = os.environ.get("LAB06_CALENDAR_ID", "primary").strip() or "primary"


def get_calendar_service():
    """Reuse matching, correctly scoped credentials; never print secret data."""
    if not CREDENTIALS_FILE.is_file():
        raise RuntimeError("Missing credentials.json. Download the Desktop OAuth client configuration locally.")
    try:
        client = json.loads(CREDENTIALS_FILE.read_text(encoding="utf-8-sig"))["installed"]
        client_id = client["client_id"]
    except (OSError, ValueError, KeyError, TypeError):
        raise RuntimeError("Invalid Desktop OAuth credentials.json.") from None
    creds = None
    if TOKEN_FILE.is_file():
        try:
            info = json.loads(TOKEN_FILE.read_text(encoding="utf-8-sig"))
            if info.get("client_id") != client_id or set(info.get("scopes") or []) != set(SCOPES):
                raise ValueError("Client or scope mismatch")
            creds = Credentials.from_authorized_user_info(info, SCOPES)
        except (OSError, ValueError, TypeError, KeyError, AttributeError):
            raise RuntimeError("Saved token is invalid or belongs to a different client/scope. Move token.json out of the project and reauthorise.") from None
    if not creds or not creds.valid:
        if creds and creds.refresh_token:
            try:
                creds.refresh(Request())
            except Exception:
                raise RuntimeError("OAuth refresh failed. Move token.json out of the project and reauthorise with the test account.") from None
        else:
            flow = InstalledAppFlow.from_client_secrets_file(str(CREDENTIALS_FILE), SCOPES)
            creds = flow.run_local_server(port=0, authorization_prompt_message="Complete authorisation in the browser.")
        if not creds.valid or not creds.has_scopes(SCOPES):
            raise RuntimeError("Required Calendar event permission was not granted.")
        TOKEN_FILE.write_text(creds.to_json(), encoding="utf-8")
    return build("calendar", "v3", credentials=creds)


def _error_message(action, exc):
    if isinstance(exc, HttpError):
        return f"Google Calendar API error during {action} (HTTP {getattr(exc.resp, 'status', 'unknown')}). Check API activation and account permissions."
    if isinstance(exc, RuntimeError):
        # Only known, locally generated messages are surfaced.
        prefixes = ("Missing credentials.json", "Invalid Desktop OAuth", "Saved token is invalid", "OAuth refresh failed", "Required Calendar event permission")
        if str(exc).startswith(prefixes):
            return str(exc)
    return f"Calendar {action} failed ({type(exc).__name__}). Check connectivity and authentication."


def _local_event_time(value):
    if value.get("dateTime"):
        dt = datetime.fromisoformat(value["dateTime"])
        if dt.tzinfo is None:
            return value["dateTime"] + " (timezone unspecified)"
        return dt.astimezone(SRI_LANKA_TZ).isoformat()
    return value.get("date", "Unknown") + " (all-day; end date exclusive)"


def get_today_schedule() -> str:
    """Retrieve all pages of events overlapping today's local time window."""
    try:
        service = get_calendar_service()
        today = datetime.now(SRI_LANKA_TZ).date()
        start = datetime.combine(today, time.min, tzinfo=SRI_LANKA_TZ)
        end = start + timedelta(days=1)
        events = []
        page_token = None
        seen = set()
        while True:
            params = dict(calendarId=CALENDAR_ID, timeMin=start.isoformat(),
                          timeMax=end.isoformat(), singleEvents=True,
                          orderBy="startTime", timeZone="Asia/Colombo", maxResults=250)
            if page_token:
                params["pageToken"] = page_token
            result = service.events().list(**params).execute()
            events.extend(result.get("items", []))
            page_token = result.get("nextPageToken")
            if not page_token:
                break
            if page_token in seen:
                raise RuntimeError("Repeated pagination token")
            seen.add(page_token)
        if not events:
            return f"No calendar events scheduled for today ({today} Asia/Colombo)."
        lines = [f"Today's Schedule ({today} Asia/Colombo) — {len(events)} event(s):"]
        for ev in events:
            lines.append(f"- {ev.get('summary', '(No Title)')}: {_local_event_time(ev.get('start', {}))} -> {_local_event_time(ev.get('end', {}))}")
        return "\n".join(lines)
    except Exception as exc:
        return _error_message("schedule retrieval", exc)


def _parse_datetime(value):
    if not isinstance(value, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}[T ]\d{2}:\d{2}(?::\d{2})?(?:Z|[+-]\d{2}:\d{2})?", value.strip()):
        raise ValueError("Expected ISO date and time")
    dt = datetime.fromisoformat(value.strip())
    return dt.replace(tzinfo=SRI_LANKA_TZ) if dt.tzinfo is None else dt.astimezone(SRI_LANKA_TZ)


def validate_and_parse_event(summary: str, start_iso: str, end_iso: str | None = None,
                             duration_minutes: int | None = 60, description: str | None = "") -> tuple[bool, str, dict]:
    """Validate a single timed event. Naive times are interpreted as Sri Lankan time."""
    if not isinstance(summary, str) or not summary.strip() or len(summary.strip()) > 200 or any(ord(c) < 32 for c in summary):
        return False, "Event title must be 1–200 characters without control characters.", {}
    if description is None:
        description = ""
    if not isinstance(description, str) or len(description) > 2000 or any(ord(c) < 32 and c not in "\r\n\t" for c in description):
        return False, "Invalid event description (maximum 2000 characters).", {}
    try:
        start = _parse_datetime(start_iso)
    except (ValueError, TypeError, OverflowError):
        return False, "Invalid start time. Use YYYY-MM-DDTHH:MM:SS+05:30.", {}
    try:
        if end_iso is not None and end_iso != "":
            end = _parse_datetime(end_iso)
        else:
            if duration_minutes is None:
                duration_minutes = 60
            if type(duration_minutes) is not int or not 1 <= duration_minutes <= 1440:
                return False, "Duration must be an integer from 1 to 1440 minutes.", {}
            end = start + timedelta(minutes=duration_minutes)
    except (ValueError, TypeError, OverflowError):
        return False, "Invalid end time or duration.", {}
    if end <= start:
        return False, "End time must be after start time.", {}
    if end - start > timedelta(days=1):
        return False, "Lab test events must be at most 24 hours long.", {}
    return True, "Valid event details.", {
        "summary": summary.strip(), "description": description.strip(),
        "start": {"dateTime": start.isoformat(), "timeZone": "Asia/Colombo"},
        "end": {"dateTime": end.isoformat(), "timeZone": "Asia/Colombo"},
    }


def create_calendar_event(summary: str, start_iso: str, end_iso: str | None = None,
                          duration_minutes: int | None = 60, description: str | None = "", approved: bool = False) -> str:
    """Perform one insert only when the application has obtained explicit approval."""
    ok, message, body = validate_and_parse_event(summary, start_iso, end_iso, duration_minutes, description)
    if not ok:
        return f"Validation failed: {message}"
    if approved is not True:
        return "Approval required. No event created."
    try:
        service = get_calendar_service()
        # No attendee addresses supplied; no guest invitations are requested.
        created = service.events().insert(calendarId=CALENDAR_ID, body=body, sendUpdates="none").execute(num_retries=0)
        if not created.get("id"):
            return "Insert response lacked an event ID. Verify Calendar before retrying."
        return (f"Event created: {created.get('summary', body['summary'])}\n"
                f"Start: {created.get('start', {}).get('dateTime', body['start']['dateTime'])}\n"
                f"End: {created.get('end', {}).get('dateTime', body['end']['dateTime'])}\n"
                f"Event ID: {created['id']}")
    except Exception as exc:
        return _error_message("event creation", exc) + " Verify Calendar before retrying; the outcome may be uncertain."


if __name__ == "__main__":
    print(get_today_schedule())
