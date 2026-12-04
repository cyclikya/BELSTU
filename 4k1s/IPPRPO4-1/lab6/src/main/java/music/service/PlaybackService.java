package music.service;

import io.micrometer.core.instrument.Counter;
import io.micrometer.core.instrument.MeterRegistry;
import io.micrometer.core.instrument.Timer;
import music.model.Track;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

import java.util.HashMap;
import java.util.Map;

public class PlaybackService {
    private static final Logger LOGGER = LoggerFactory.getLogger(PlaybackService.class);

    private final MeterRegistry registry;
    private final Map<Integer, Track> availableTracks = new HashMap<>();
    private final Counter operations;
    private final Counter successfulOperations;
    private final Counter errors;
    private final Timer duration;

    public PlaybackService(MeterRegistry registry) {
        this.registry = registry;
        operations = Counter.builder("music.playback.operations")
                .description("Total track playback attempts")
                .register(registry);
        successfulOperations = Counter.builder("music.playback.success")
                .description("Successful track playbacks")
                .register(registry);
        errors = Counter.builder("music.playback.errors")
                .description("Attempts to play unavailable tracks")
                .register(registry);
        duration = Timer.builder("music.playback.duration")
                .description("Track playback operation duration")
                .register(registry);
    }

    public void registerTrack(Track track) {
        availableTracks.put(track.getId(), track);
    }

    public Track playTrack(int trackId) {
        operations.increment();
        Timer.Sample sample = Timer.start(registry);
        try {
            Track track = availableTracks.get(trackId);
            if (track == null) {
                errors.increment();
                LOGGER.warn("Невозможно воспроизвести недоступный трек {}", trackId);
                throw new IllegalArgumentException("Трек недоступен");
            }
            successfulOperations.increment();
            LOGGER.info("Трек {} успешно воспроизводится: {}", trackId, track.getTitle());
            return track;
        } finally {
            sample.stop(duration);
        }
    }
}
