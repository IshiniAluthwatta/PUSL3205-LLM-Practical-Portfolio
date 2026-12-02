import re
import uuid
from decimal import Decimal
import platform
import subprocess
import time
from datetime import datetime
from pathlib import Path
import psutil

try:
    import pyautogui
except (ImportError, OSError, KeyError, NotImplementedError):
    pyautogui = None

try:
    import pygetwindow as gw
except (ImportError, OSError, KeyError, NotImplementedError):
    gw = None


def get_current_datetime() -> str:
    """Return the current local date and time with timezone info."""
    now = datetime.now().astimezone()
    return now.strftime("%Y-%m-%d %H:%M:%S %Z (%z)")


SANDBOX = (Path(__file__).resolve().parent / "sandbox").resolve()


def _sandbox_path(value: str) -> Path:
    """Resolve relative names inside sandbox; reject paths escaping it."""
    candidate = Path(value)
    if not candidate.is_absolute():
        parts = candidate.parts
        if parts and parts[0].lower() == "sandbox":
            candidate = Path(*parts[1:])
        candidate = SANDBOX / candidate
    target = candidate.resolve()
    if not target.is_relative_to(SANDBOX):
        raise ValueError("Only the laboratory sandbox is allowed.")
    return target


def _focus_window(matches_title, description: str):
    """Try automatic activation, then request safe manual focus if necessary."""
    if platform.system() != "Windows" or gw is None or pyautogui is None:
        raise RuntimeError("This desktop test requires Windows and the GUI libraries.")
    deadline = time.monotonic() + 8
    while time.monotonic() < deadline:
        active = gw.getActiveWindow()
        if active and matches_title(active.title):
            return active
        windows = [w for w in gw.getAllWindows() if matches_title(w.title)]
        if len(windows) == 1:
            try:
                win = windows[0]
                if win.isMinimized:
                    win.restore()
                win.activate()
                time.sleep(0.4)
                active = gw.getActiveWindow()
                if active and active == win and matches_title(active.title):
                    return active
            except Exception:
                # Windows can deny foreground activation; never type blindly.
                break
        time.sleep(0.3)
    print(f"Click inside {description} within 8 seconds. Do not switch windows.", flush=True)
    time.sleep(8)
    active = gw.getActiveWindow()
    if active is None or not matches_title(active.title):
        raise RuntimeError(f"{description} is not active; no keyboard input sent.")
    return active


def _verify_focus(window, matches_title):
    active = gw.getActiveWindow()
    if active is None or active != window or not matches_title(active.title):
        raise RuntimeError("Target window lost focus; keyboard automation stopped.")


def _type_checked(window, matches_title, text: str):
    for character in text:
        _verify_focus(window, matches_title)
        pyautogui.write(character, interval=0.06)


def open_calculator(expression: str) -> str:
    """Enter a simple two-operand expression in Windows Calculator."""
    expression = expression.replace("×", "*").replace("÷", "/").strip()
    match = re.fullmatch(r"([0-9]{1,9}(?:\.[0-9]{1,6})?)\s*([+*/-])\s*([0-9]{1,9}(?:\.[0-9]{1,6})?)", expression)
    if not match:
        return "Error: supply two non-negative numbers and one operator (+, -, *, /), e.g. 25*4."
    a, operator, b = match.groups()
    x, y = Decimal(a), Decimal(b)
    if operator == "/" and y == 0:
        return "Error: division by zero. No GUI action taken."
    expected = {"+": lambda: x+y, "-": lambda: x-y,
                "*": lambda: x*y, "/": lambda: x/y}[operator]()
    if platform.system() != "Windows" or gw is None or pyautogui is None:
        return "Error: Windows desktop automation is unavailable."
    try:
        matches = lambda title: title == "Calculator"
        if not any(matches(w.title) for w in gw.getAllWindows()):
            subprocess.Popen(["calc.exe"])
        win = _focus_window(matches, "Windows Calculator")
        _verify_focus(win, matches)
        pyautogui.press("esc")
        _type_checked(win, matches, a + operator + b)
        _verify_focus(win, matches)
        pyautogui.press("enter")
        return (f"Entered {a} {operator} {b} into Windows Calculator. "
                f"Expected result (Python calculation): {expected}. "
                "Verify the actual Calculator display visually.")
    except Exception as exc:
        return f"Calculator automation failed or stopped: {exc}"


def open_and_type_notepad(text: str) -> str:
    """Type printable ASCII into a new, dedicated sandbox document only."""
    if not text or len(text) > 500 or any(not 32 <= ord(c) <= 126 for c in text):
        return "Error: enter 1–500 printable ASCII characters for this keyboard demonstration."
    if platform.system() != "Windows" or gw is None or pyautogui is None:
        return "Error: Windows desktop automation is unavailable."
    try:
        SANDBOX.mkdir(parents=True, exist_ok=True)
        target = SANDBOX / f"Lab06_Notepad_Demo_{uuid.uuid4().hex[:10]}.txt"
        target.touch(exist_ok=False)
        subprocess.Popen(["notepad.exe", str(target)])
        # Windows Notepad may display the filename with or without extension.
        names = {f"{target.name} - Notepad", f"{target.stem} - Notepad"}
        matches = lambda title: title.lstrip("*").strip() in names
        win = _focus_window(matches, target.name + " in Notepad")
        _type_checked(win, matches, text)
        _verify_focus(win, matches)
        pyautogui.hotkey("ctrl", "s")
        for _ in range(10):
            if target.read_text(encoding="utf-8-sig") == text:
                return f"Typed and verified saved text in {target.name}: {text}"
            time.sleep(0.3)
        return f"Keyboard input sent to {target.name}, but saved content could not be verified. Check the window."
    except Exception as exc:
        return f"Notepad automation failed or stopped: {exc}"


def search_files(root_dir: str = "sandbox", pattern: str = "*", max_results: int = 25) -> str:
    """Search only the lab sandbox using a simple filename glob."""
    try:
        base = _sandbox_path(root_dir)
        if not base.is_dir():
            return "Error: sandbox directory does not exist."
        if not pattern or any(c in pattern for c in ("/", "\\", ":")) or pattern == "..":
            return "Error: use a filename glob such as *.pdf."
        if not 1 <= int(max_results) <= 100:
            return "Error: max_results must be between 1 and 100."
        matches = sorted(str(p.relative_to(SANDBOX)) for p in base.rglob(pattern)
                         if p.is_file() and p.resolve().is_relative_to(SANDBOX))
        if not matches:
            return f"No files matching {pattern!r} found in sandbox."
        return f"Found {len(matches)} matching file(s); showing up to {max_results}:\n" + "\n".join(matches[:int(max_results)])
    except (ValueError, OSError) as exc:
        return f"File search failed: {exc}"


def create_text_file(file_path: str, content: str = "") -> str:
    """Create a UTF-8 .txt file inside sandbox without overwriting."""
    try:
        target = _sandbox_path(file_path)
        if target.suffix.lower() != ".txt" or len(content) > 10000:
            return "Error: only .txt files with at most 10,000 characters are permitted."
        if not target.parent.is_dir():
            return "Error: target directory does not exist inside sandbox."
        with target.open("x", encoding="utf-8") as f:
            f.write(content)
        return f"Created file: {target.relative_to(SANDBOX)}"
    except FileExistsError:
        return "Error: file already exists; it was not overwritten."
    except (ValueError, OSError) as exc:
        return f"Error creating file: {exc}"


def get_system_info() -> str:
    """Return basic OS and hardware resource summary using platform and psutil."""
    vm = psutil.virtual_memory()
    disk = psutil.disk_usage(Path.home().anchor or "/")
    return (
        f"OS: {platform.system()} {platform.release()} ({platform.machine()})\n"
        f"Processor: {platform.processor() or platform.machine()}\n"
        f"CPU Cores: {psutil.cpu_count(logical=True)} (logical) / {psutil.cpu_count(logical=False)} (physical)\n"
        f"CPU Usage: {psutil.cpu_percent(interval=0.5)}%\n"
        f"RAM Usage: {vm.percent}% ({round(vm.used / (1024**3), 2)} GB / {round(vm.total / (1024**3), 2)} GB)\n"
        f"Disk Usage: {disk.percent}% ({round(disk.used / (1024**3), 2)} GB / {round(disk.total / (1024**3), 2)} GB)"
    )


ALL_TOOLS = [
    get_current_datetime,
    open_calculator,
    open_and_type_notepad,
    search_files,
    create_text_file,
    get_system_info,
]
