using CalculatorGrpc;
using Grpc.Core;
using Grpc.Net.Client;

var address = args.Length > 0 ? args[0] : "http://localhost:5001";
using var channel = GrpcChannel.ForAddress(address);
var client = new Calculator.CalculatorClient(channel);

Console.WriteLine($"gRPCClient01 -> {address}");

await Print("SUM(10, 4)", async () => (await client.SumAsync(new BinaryRequest { X = 10, Y = 4 })).Result);
await Print("SUB(10, 4)", async () => (await client.SubAsync(new BinaryRequest { X = 10, Y = 4 })).Result);
await Print("MUL(10, 4)", async () => (await client.MulAsync(new BinaryRequest { X = 10, Y = 4 })).Result);
await Print("DIV(10, 4)", async () => (await client.DivAsync(new BinaryRequest { X = 10, Y = 4 })).Result);
await Print("FACT(5)", async () => (await client.FactAsync(new FactorialRequest { X = 5 })).Result);

Console.WriteLine("\nПроверка исключений:");
await Print("DIV(10, 0)", async () => (await client.DivAsync(new BinaryRequest { X = 10, Y = 0 })).Result);
await Print("FACT(13)", async () => (await client.FactAsync(new FactorialRequest { X = 13 })).Result);

static async Task Print<T>(string title, Func<Task<T>> call)
{
    try
    {
        Console.WriteLine($"{title} = {await call()}");
    }
    catch (RpcException error)
    {
        Console.WriteLine($"{title} -> ошибка {error.StatusCode}: {error.Status.Detail}");
    }
}
