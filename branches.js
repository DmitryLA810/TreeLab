const {parse,build,analyze}=require('./algorithms');
const r=analyze(build(parse(require('fs').readFileSync(0,'utf8'))));
process.stdout.write(r.branches.map(v=>v+'\n').join(''));
