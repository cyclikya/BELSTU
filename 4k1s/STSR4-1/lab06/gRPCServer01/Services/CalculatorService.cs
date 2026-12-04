using CalculatorGrpc;
using Grpc.Core;

namespace gRPCServer01.Services;

public sealed class CalculatorService : Calculator.CalculatorBase
{
    public override Task<DoubleReply> Sum(BinaryRequest request, ServerCallContext context) =>
        Task.FromResult(new DoubleReply { Result = request.X + request.Y });

    public override Task<DoubleReply> Sub(BinaryRequest request, ServerCallContext context) =>
        Task.FromResult(new DoubleReply { Result = request.X - request.Y });

    public override Task<DoubleReply> Mul(BinaryRequest request, ServerCallContext context) =>
        Task.FromResult(new DoubleReply { Result = request.X * request.Y });

    public override Task<DoubleReply> Div(BinaryRequest request, ServerCallContext context)
    {
        if (request.Y == 0)
            throw new RpcException(new Status(StatusCode.InvalidArgument, "Деление на ноль невозможно"));

        return Task.FromResult(new DoubleReply { Result = request.X / request.Y });
    }

    public override Task<IntReply> Fact(FactorialRequest request, ServerCallContext context)
    {
        if (request.X < 0)
            throw new RpcException(new Status(StatusCode.InvalidArgument, "Факториал определён только для неотрицательных чисел"));
        if (request.X > 12)
            throw new RpcException(new Status(StatusCode.OutOfRange, "Результат факториала не помещается в Int32"));

        var result = 1;
        for (var i = 2; i <= request.X; i++)
            result = checked(result * i);

        return Task.FromResult(new IntReply { Result = result });
    }
}
