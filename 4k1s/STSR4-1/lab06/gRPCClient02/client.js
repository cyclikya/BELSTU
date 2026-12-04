const path = require('path');
const grpc = require('@grpc/grpc-js');
const protoLoader = require('@grpc/proto-loader');

const address = process.argv[2] || '127.0.0.1:5002';
const protoPath = path.join(__dirname, '..', 'proto', 'calculator.proto');
const definition = protoLoader.loadSync(protoPath, { defaults: true });
const calculator = grpc.loadPackageDefinition(definition).calculator;
const client = new calculator.Calculator(address, grpc.credentials.createInsecure());

function call(method, request) {
  return new Promise((resolve) => {
    client[method](request, (error, response) => {
      if (error) resolve({ error });
      else resolve({ result: response.result });
    });
  });
}

async function print(title, method, request) {
  const response = await call(method, request);
  if (response.error)
    console.log(`${title} -> ошибка ${response.error.code}: ${response.error.details}`);
  else
    console.log(`${title} = ${response.result}`);
}

async function main() {
  console.log(`gRPCClient02 -> ${address}`);
  await print('SUM(10, 4)', 'sum', { x: 10, y: 4 });
  await print('SUB(10, 4)', 'sub', { x: 10, y: 4 });
  await print('MUL(10, 4)', 'mul', { x: 10, y: 4 });
  await print('DIV(10, 4)', 'div', { x: 10, y: 4 });
  await print('FACT(5)', 'fact', { x: 5 });

  console.log('\nПроверка исключений:');
  await print('DIV(10, 0)', 'div', { x: 10, y: 0 });
  await print('FACT(13)', 'fact', { x: 13 });
  client.close();
}

main().catch((error) => {
  console.error(error);
  process.exitCode = 1;
});
