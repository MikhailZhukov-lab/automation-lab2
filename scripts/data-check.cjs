const fs=require('node:fs');
const {faker}=require('@faker-js/faker');
// The actual TypeScript factory is loaded using Node's built-in type stripping.
const {makeCustomer,hash}=require('../tests/data/factories.ts');
const seed=hash('Лабораторна 8 > власні дані');
faker.seed(seed); const first=makeCustomer();
faker.seed(seed); const repeated=makeCustomer();
faker.seed(seed); const negative=makeCustomer({lastName:''});
if(JSON.stringify(first)!==JSON.stringify(repeated)||negative.lastName!=='') throw Error('Factory verification failed');
const result={seed,first,repeated,negative,reproducible:true};
fs.writeFileSync('artifacts/data-check.json',JSON.stringify(result,null,2));
console.log(JSON.stringify(result,null,2));
