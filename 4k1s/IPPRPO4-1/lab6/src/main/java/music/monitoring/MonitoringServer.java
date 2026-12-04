package music.monitoring;

import com.sun.net.httpserver.HttpExchange;
import com.sun.net.httpserver.HttpServer;
import io.micrometer.prometheusmetrics.PrometheusMeterRegistry;
import music.model.Track;
import music.service.PlaybackService;

import java.io.IOException;
import java.io.OutputStream;
import java.net.InetSocketAddress;
import java.nio.charset.StandardCharsets;

public class MonitoringServer {
    private static final String TEXT_CONTENT_TYPE = "text/plain; charset=UTF-8";

    private final HttpServer server;
    private final PrometheusMeterRegistry registry;
    private final PlaybackService playbackService;

    public MonitoringServer(int port, PrometheusMeterRegistry registry, PlaybackService playbackService)
            throws IOException {
        this.registry = registry;
        this.playbackService = playbackService;
        server = HttpServer.create(new InetSocketAddress(port), 0);
        server.createContext("/metrics", this::handleMetrics);
        server.createContext("/play", this::handlePlayback);
        server.createContext("/", this::handleHelp);
    }

    public void start() {
        server.start();
    }

    public void stop() {
        server.stop(0);
    }

    private void handleMetrics(HttpExchange exchange) throws IOException {
        if (!"GET".equals(exchange.getRequestMethod())) {
            sendResponse(exchange, 405, "Используйте GET");
            return;
        }
        sendResponse(exchange, 200, registry.scrape());
    }

    private void handlePlayback(HttpExchange exchange) throws IOException {
        if (!"GET".equals(exchange.getRequestMethod())) {
            sendResponse(exchange, 405, "Используйте GET");
            return;
        }
        Integer trackId = readTrackId(exchange.getRequestURI().getRawQuery());
        if (trackId == null) {
            sendResponse(exchange, 400, "Укажите trackId: /play?trackId=1");
            return;
        }
        try {
            Track track = playbackService.playTrack(trackId);
            sendResponse(exchange, 200, "Воспроизводится: " + track.getTitle());
        } catch (IllegalArgumentException exception) {
            sendResponse(exchange, 404, exception.getMessage());
        }
    }

    private void handleHelp(HttpExchange exchange) throws IOException {
        String help = "Музыкальный сервис\n"
                + "/play?trackId=1 - успешное воспроизведение\n"
                + "/play?trackId=999 - недоступный трек\n"
                + "/metrics - метрики Prometheus\n";
        sendResponse(exchange, 200, help);
    }

    private Integer readTrackId(String query) {
        if (query == null || !query.startsWith("trackId=")) {
            return null;
        }
        try {
            return Integer.valueOf(query.substring("trackId=".length()));
        } catch (NumberFormatException exception) {
            return null;
        }
    }

    private void sendResponse(HttpExchange exchange, int status, String response) throws IOException {
        byte[] bytes = response.getBytes(StandardCharsets.UTF_8);
        exchange.getResponseHeaders().set("Content-Type", TEXT_CONTENT_TYPE);
        exchange.sendResponseHeaders(status, bytes.length);
        try (OutputStream output = exchange.getResponseBody()) {
            output.write(bytes);
        }
    }
}
