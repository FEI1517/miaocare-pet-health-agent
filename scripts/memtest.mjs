import { handleChat } from '../src/agent.mjs';
import { extractFactsFromText } from '../src/memory.mjs';
console.log(extractFactsFromText('狗狗偷吃了巧克力怎么办？'));
let r=await handleChat({message:'狗狗偷吃了巧克力怎么办？',profile:{species:'cat',ageMonths:3,ageRaw:'3个月',vaccination:'unvaccinated'}});
console.log(r.profile,r.memory,r.reply.urgency);
