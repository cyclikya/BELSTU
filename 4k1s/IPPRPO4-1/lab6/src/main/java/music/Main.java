package music;

import io.micrometer.prometheusmetrics.PrometheusConfig;
import io.micrometer.prometheusmetrics.PrometheusMeterRegistry;
import music.model.Track;
import music.monitoring.MonitoringServer;
import music.service.PlaybackService;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

import java.io.IOException;

public class Main {
    private static final Logger LOGGER = LoggerFactory.getLogger(Main.class);
    private static final int APPLICATION_PORT = 8081;

    public static void main(String[] args) throws IOException {
        PrometheusMeterRegistry registry = new PrometheusMeterRegistry(PrometheusConfig.DEFAULT);
        PlaybackService playbackService = new PlaybackService(registry);

        playbackService.registerTrack(new Track(1, "Днями и ночами", "Бушидо Джо"));
        playbackService.registerTrack(new Track(2, "Колыбельная", "Мильковский"));

        MonitoringServer server = new MonitoringServer(APPLICATION_PORT, registry, playbackService);
        server.start();

        LOGGER.info("Музыкальный сервис запущен: http://localhost:{}", APPLICATION_PORT);
        LOGGER.info("Метрики: http://localhost:{}/metrics", APPLICATION_PORT);
        LOGGER.info("Воспроизведение: http://localhost:{}/play?trackId=1", APPLICATION_PORT);
        LOGGER.info("Ошибка: http://localhost:{}/play?trackId=999", APPLICATION_PORT);
    }
}
