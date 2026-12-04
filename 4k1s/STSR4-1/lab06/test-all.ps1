$ErrorActionPreference = 'Stop'
$root = $PSScriptRoot

$csharpServer = $null
$nodeServer = $null
try {
    $serverDll = "$root\gRPCServer01\bin\Debug\net10.0\gRPCServer01.dll"
    $csharpServer = Start-Process dotnet -ArgumentList $serverDll -WorkingDirectory "$root\gRPCServer01" -PassThru -WindowStyle Hidden
    $nodeServer = Start-Process node -ArgumentList "$root\gRPCServer02\server.js" -WorkingDirectory "$root\gRPCServer02" -PassThru -WindowStyle Hidden
    Start-Sleep -Seconds 3

    Write-Host "`n=== C# client -> C# server ===" -ForegroundColor Cyan
    dotnet run --no-build --project "$root\gRPCClient01\gRPCClient01.csproj" -- http://localhost:5001

    Write-Host "`n=== Node.js client -> Node.js server ===" -ForegroundColor Cyan
    node "$root\gRPCClient02\client.js" 127.0.0.1:5002

    Write-Host "`n=== Node.js client -> C# server ===" -ForegroundColor Cyan
    node "$root\gRPCClient02\client.js" 127.0.0.1:5001

    Write-Host "`n=== C# client -> Node.js server ===" -ForegroundColor Cyan
    dotnet run --no-build --project "$root\gRPCClient01\gRPCClient01.csproj" -- http://localhost:5002
}
finally {
    if ($csharpServer -and -not $csharpServer.HasExited) { Stop-Process -Id $csharpServer.Id -Force }
    if ($nodeServer -and -not $nodeServer.HasExited) { Stop-Process -Id $nodeServer.Id -Force }
}
