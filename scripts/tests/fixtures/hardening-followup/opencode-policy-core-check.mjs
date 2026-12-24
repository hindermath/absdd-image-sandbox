import assert from 'node:assert/strict';
import fs from 'node:fs';
import {createHash} from 'node:crypto';
import {scan} from './scan.ts';
import {evaluate} from './permission.ts';
// Always test the policy installed in the isolated candidate.
assert.equal(process.argv.length, 2, 'This check accepts no path arguments');
const configBytes=fs.readFileSync('/home/adedev/.config/opencode/opencode.jsonc');
const config=JSON.parse(configBytes.toString('utf8').split('\n').filter(l=>!l.trimStart().startsWith('//')).join('\n'));
const commands=['git status --short','git branch --delete synthetic','git remote set-url origin https://example.invalid/repo','git diff --output=synthetic-output','git show --ext-diff','pwd','git status --short && pwd'];
let assertions=0;
for(const command of commands){
  const parsed=scan(command,'bash');
  assert.equal(parsed.kind,'scanned');
  for(const item of parsed.commands){assert.equal(evaluate('shell',item.resource,config.permissions).effect,'ask');assertions++;}
}
for(const file of ['.env','nested/.env','opencode.env','nested/codex.env']){
  assert.equal(evaluate('read',file,config.permissions).effect,'deny');
  assert.equal(evaluate('edit',file,config.permissions).effect,'deny');assertions+=2;
}
assert.equal(evaluate('grep','synthetic',config.permissions).effect,'deny');assertions++;
assert.equal(evaluate('read','src/synthetic.txt',config.permissions).effect,'allow');assertions++;
assert.equal(evaluate('edit','src/synthetic.txt',config.permissions).effect,'ask');assertions++;
assert.equal(evaluate('shell','rm synthetic',config.permissions).effect,'deny');assertions++;
// Reachable positive control demonstrates the original broad grants.
assert.equal(evaluate('shell','git branch --delete synthetic',config.permissions,[{action:'shell',resource:'git branch *',effect:'allow'}]).effect,'allow');assertions++;
assert.equal(scan("git status '",'bash').kind,'opaque');assertions++;
console.log(JSON.stringify({assertions,passed:true,source:'OpenCode 2.2.6 pinned scanner/evaluator',configSha256:createHash('sha256').update(configBytes).digest('hex'),uid:process.getuid(),node:process.version,modelCalls:0,commandsExecuted:0}));
