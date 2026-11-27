const {parse,build,analyze}=require('./algorithms');
console.log(analyze(build(parse(require('fs').readFileSync(0,'utf8')))).balanced?'YES':'NO');
