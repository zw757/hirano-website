// Keep browser-cached shared styles and scripts in sync with each release.
import {readFileSync,writeFileSync,readdirSync,existsSync} from 'node:fs';
import {createHash} from 'node:crypto';
for(const name of readdirSync('dist').filter(name=>name.endsWith('.html'))){
 const path='dist/'+name;
 const html=readFileSync(path,'utf8').replace(/\b(src|href)="([^\"]+)"/g,(match,attr,url)=>{
  const asset=url.split('?')[0];
  if(!/\.(css|js|svg)$/.test(asset)||asset.includes('://')||!existsSync('dist/'+asset))return match;
  const version=createHash('sha256').update(readFileSync('dist/'+asset)).digest('hex').slice(0,10);
  return `${attr}="${asset}?v=${version}"`;
 });
 writeFileSync(path,html);
}
