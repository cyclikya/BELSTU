const path = require('path');
const grpc = require('@grpc/grpc-js');
const protoLoader = require('@grpc/proto-loader');

const protoPath = path.join(__dirname, '..', 'proto', 'calculator.proto');
const definition = protoLoader.loadSync(protoPath, { defaults: true });
const calculator = grpc.loadPackageDefinition(definition).calculator;

function success(callback, result) {
  callback(null, { result });
}

function fail(callback, code, details) {
  callback({ code, details });
}

const service = {
  sum(call, callback) { success(callback, call.request.x + call.request.y); },
  sub(call, callback) { success(callback, call.request.x - call.request.y); },
  mul(call, callback) { success(callback, call.request.x * call.request.y); },
  div(call, callback) {
    if (call.request.y === 0)
      return fail(callback, grpc.status.INVALID_ARGUMENT, 'Деление на ноль невозможно');
    success(callback, call.request.x / call.request.y);
  },
  fact(call, callback) {
    const x = call.request.x;
    if (x < 0)
      return fail(callback, grpc.status.INVALID_ARGUMENT, 'Факториал определён только для неотрицательных чисел');
    if (x > 12)
      return fail(callback, grpc.status.OUT_OF_RANGE, 'Результат факториала не помещается в Int32');

    let result = 1;
    for (let i = 2; i <= x; i++) result *= i;
    success(callback, result);
  }
};

const server = new grpc.Server();
server.addService(calculator.Calculator.service, service);
server.bindAsync('127.0.0.1:5002', grpc.ServerCredentials.createInsecure(), (error, port) => {
  if (error) throw error;
  console.log(`gRPCServer02 запущен на порту ${port}`);
  server.start();
});
