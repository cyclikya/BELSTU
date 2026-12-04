# Лабораторная работа 6 — gRPC

## Смысл работы

Файл `proto/calculator.proto` описывает единый gRPC-контракт. По нему работают два сервера и два клиента на разных платформах:

- `gRPCServer01` — ASP.NET Core, порт 5001;
- `gRPCClient01` — консольный C#-клиент;
- `gRPCServer02` — Node.js, порт 5002;
- `gRPCClient02` — Node.js-клиент.

Оба сервера реализуют `SUM`, `SUB`, `MUL`, `DIV`, `FACT`. Деление на ноль возвращает статус `INVALID_ARGUMENT`, а факториал больше 12 — `OUT_OF_RANGE`, потому что `13!` уже не помещается в `Int32`.

## Подготовка

```powershell
Set-Location C:\General\BELSTU\4k1s\STSR4-1\lab06
dotnet restore .\gRPCServer01\gRPCServer01.csproj
dotnet restore .\gRPCClient01\gRPCClient01.csproj
Set-Location .\gRPCServer02
npm.cmd install
Set-Location ..\gRPCClient02
npm.cmd install
Set-Location ..
dotnet build .\gRPCServer01\gRPCServer01.csproj
dotnet build .\gRPCClient01\gRPCClient01.csproj
```

## Автоматическая проверка всех сочетаний

```powershell
powershell.exe -ExecutionPolicy Bypass -File .\test-all.ps1
```

Сценарий запускает оба сервера, проверяет четыре пары клиент–сервер и останавливает только созданные им процессы.

## Ручная демонстрация

В четырёх отдельных терминалах:

```powershell
dotnet run --project .\gRPCServer01\gRPCServer01.csproj
```

```powershell
node .\gRPCServer02\server.js
```

```powershell
dotnet run --project .\gRPCClient01\gRPCClient01.csproj -- http://localhost:5001
dotnet run --project .\gRPCClient01\gRPCClient01.csproj -- http://localhost:5002
```

```powershell
node .\gRPCClient02\client.js 127.0.0.1:5002
node .\gRPCClient02\client.js 127.0.0.1:5001
```
