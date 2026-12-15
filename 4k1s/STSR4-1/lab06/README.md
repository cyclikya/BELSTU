```powershell
powershell.exe -ExecutionPolicy Bypass -File .\test-all.ps1
```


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
