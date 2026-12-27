
async function refresh(){let d=await (await fetch('/api/memory')).json();document.querySelector('#memory').innerHTML='<b>Remembered details</b><p>'+esc(d.facts.join(' · ')||'Nothing saved yet')+'</p><small>'+d.turns+' messages in this session</small>'}
async function send(){let message=document.querySelector('#message').value;if(!message.trim())return;document.querySelector('#message').value='';let r=await fetch('/api/chat',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({message})});let d=await r.json();document.querySelector('#result').innerHTML='<p><b>You:</b> '+esc(message)+'</p><p><b>Assistant:</b> '+esc(d.reply)+'</p>';refresh()}
refresh();
