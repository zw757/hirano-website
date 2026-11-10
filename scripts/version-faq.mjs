import {readFileSync,writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
const version=createHash('sha256').update(readFileSync('dist/components/faq.js')).digest('hex').slice(0,10);
for(const file of ['dist/products.html','dist/contact.html']){
 const html=readFileSync(file,'utf8').replace(/src="components\/faq\.js(?:\?[^\"]*)?"/g,`src="components/faq.js?v=${version}"`);
 writeFileSync(file,html);
}
