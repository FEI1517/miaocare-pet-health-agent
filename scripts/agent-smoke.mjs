import { handleChat } from '../src/agent.mjs';
let r=await handleChat({message:'我家三个月英短今天吐了一次，精神还可以，需要去医院吗？'});
console.log(r.reply.urgency,r.reply.title,'\n',r.reply.summary,'\nmode',r.meta.engine,'trace',r.trace.map(t=>t.id+':'+t.status).join(' > '));
r=await handleChat({sessionId:r.sessionId,message:'它还没打疫苗，刚才又吐了两次，现在趴着不动'});
console.log(r.reply.urgency,r.reply.title,'\n',r.reply.summary,'\nnotice',r.reply.notice,'\nmemory',JSON.stringify(r.memory),'\nlatency',r.meta.latencyMs);
console.log(r.trace);
