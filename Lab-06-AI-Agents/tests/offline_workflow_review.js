// Offline n8n Code node tests using mock $input and node lookups; no live service calls.
const fs=require('fs'), path=require('path'); const root=process.argv[2]||path.join(__dirname,'..');
const j=JSON.parse(fs.readFileSync(path.join(root,'n8n_workflows','Lab06_Intelligent_University_Assistant_Final.json'),'utf8'));const nodes=Object.fromEntries(j.nodes.map(n=>[n.name,n]));let passed=0,total=0;
function test(name,fn){total++;try{if(!fn())throw Error('assertion failed');passed++;console.log('PASS\t'+name)}catch(e){console.log('FAIL\t'+name+'\t'+e.message)}}
function run(name,data,refs={},rows=[data]){const fn=new Function('$input','$',nodes[name].parameters.jsCode);return fn({first:()=>({json:data}),all:()=>rows.map(json=>({json}))},key=>({first:()=>({json:refs[key]||{}})}))[0].json}
for(const n of j.nodes.filter(n=>n.parameters.jsCode))test('JS syntax: '+n.name,()=>!!new Function('$input','$',n.parameters.jsCode));
const parse=q=>run('Parse Administrative Command',{chatInput:q});
for(const [q,ok] of [['Update student | STU002 | Submitted',true],['Update student | STU002 | Pending',true],['Update student | STU002 | Done',false],['Update student | BAD | Pending',false],['Create document | Test | Content',true],['Create document | Test |',false],['Send email | test@example.com | Test | Content',true],['Send email | bad | Test | Content',false]])test('Parser: '+q,()=>parse(q).adminValid===ok);
test('Non-admin route',()=>!parse('What is my name?').adminAction);
const refs={'Parse Administrative Command':{details:{student_id:'STU002',status:'Submitted',title:'Demo',recipient:'test@example.com',subject:'Test'}},'Create Google Document':{id:'test-doc'}};
for(const [name,rows,ok] of [['Unique match',[{Student_ID:'STU002'}],true],['No match',[],false],['Duplicate ID',[{Student_ID:'STU002'},{Student_ID:'STU002'}],false]])test(name,()=>run('Verify Student Match',{},refs,rows).found===ok);
test('Student readback matches',()=>run('Verify Student Update',{},refs,[{Student_ID:'STU002',Assignment_Status:'Submitted'}]).output.includes('record verified'));
test('Student readback mismatch',()=>run('Verify Student Update',{},refs,[{Student_ID:'STU002',Assignment_Status:'Pending'}]).output.includes('could not be verified'));
test('Docs response confirmation',()=>run('Verify Document Creation',{documentId:'test-doc',replies:[{}]},refs).output.includes('content inserted'));
test('Docs response mismatch',()=>run('Verify Document Creation',{documentId:'wrong',replies:[{}]},refs).output.includes('could not be verified'));
test('Gmail accepted message ID',()=>run('Verify Gmail Delivery Request',{id:'test-id'},refs).output.includes('accepted'));
test('Gmail missing ID',()=>run('Verify Gmail Delivery Request',{},refs).output.includes('could not be verified'));
const start='2026-12-03T10:00:00+05:30',end='2026-12-03T10:30:00+05:30';const event={id:'test',summary:'Demo',status:'confirmed',start:{dateTime:start},end:{dateTime:end}};const call=(tool,toolInput,observation,extra={})=>({action:{tool,toolInput,...extra},observation:JSON.stringify(observation)});const val=(q,steps)=>run('Validate Calendar Response',{output:'Unverified model reply',intermediateSteps:steps},{'When chat message received':{chatInput:q}}).output;
test('Calendar actual schedule formatting',()=>val('Check calendar',[call('Get_many_events_in_Google_Calendar',{},[event])]).includes('2026-12-03 10:30'));
test('Calendar no events',()=>val('Check calendar',[call('Get_many_events_in_Google_Calendar',{},[])]).includes('No events'));
test('Calendar creation confirmed',()=>val('Create calendar event',[call('Create_an_event_in_Google_Calendar',{event_title:'Demo',start_time:start,end_time:end},[event])]).includes('created after human approval'));
test('Calendar creation rejected',()=>val('Create calendar event',[call('Create_an_event_in_Google_Calendar',{},[],{hitlDenied:true})]).includes('was rejected'));
test('Calendar creation mismatch',()=>val('Create calendar event',[call('Create_an_event_in_Google_Calendar',{event_title:'Wrong',start_time:start,end_time:end},[event])]).includes('could not be verified'));
for(const available of [true,false])test('Calendar availability '+available,()=>val('Check calendar availability',[call('Calendar_Availability',{start_time:start,end_time:end},[{available}])]).includes(available?'slot is available':'slot is unavailable'));
test('Calendar no actual availability call',()=>val('Check calendar availability',[]).includes('could not be verified'));
test('General plain text',()=>run('Normalize General Response',{output:'Hello'}).output==='Hello');
test('General None JSON',()=>run('Normalize General Response',{output:'{"name":"None","parameters":{"input":"Hello"}}'}).output==='Hello');
test('General fake tool JSON',()=>run('Normalize General Response',{output:'{"name":"explain","parameters":{"input":"RAG"}}'}).output.includes('invalid tool-style'));
console.log(`PASS ${passed}/${total}`);process.exitCode=passed===total?0:1;
