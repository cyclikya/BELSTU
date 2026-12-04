# Лабораторная работа 6

Приложение публикует метрики воспроизведения треков через Micrometer в формате Prometheus.

## Запуск

В PowerShell из каталога проекта:

```powershell
$env:JAVA_HOME = "C:\Users\vugor\.jdks\temurin-21.0.12.1"
$env:Path = "$env:JAVA_HOME\bin;$env:Path"
mvn clean package
& "$env:JAVA_HOME\bin\java.exe" -jar target\music-service-1.0-SNAPSHOT.jar
```

В отдельном PowerShell:

```powershell
docker compose up -d
```

## Адреса

- приложение: http://localhost:8081/
- успешное воспроизведение: http://localhost:8081/play?trackId=1
- недоступный трек: http://localhost:8081/play?trackId=999
- метрики: http://localhost:8081/metrics
- Targets Prometheus: http://localhost:9090/targets
- запросы Prometheus: http://localhost:9090/query
- Dashboard Grafana: http://localhost:3000/d/music-service-monitoring

## Метрики

- `music_playback_operations_total` — все попытки воспроизведения;
- `music_playback_success_total` — успешные воспроизведения;
- `music_playback_errors_total` — попытки воспроизвести недоступный трек;
- `music_playback_duration_seconds` — продолжительность операций.

Для демонстрации откройте успешную ссылку несколько раз, затем ссылку недоступного трека. Через несколько
секунд значения в Prometheus и Grafana изменятся.
