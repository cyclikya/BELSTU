package music.service;

import io.micrometer.core.instrument.simple.SimpleMeterRegistry;
import music.model.Track;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertThrows;

public class PlaybackServiceTest {
    private SimpleMeterRegistry registry;
    private PlaybackService service;

    @BeforeEach
    void setUp() {
        registry = new SimpleMeterRegistry();
        service = new PlaybackService(registry);
        service.registerTrack(new Track(1, "Днями и ночами", "Бушидо Джо"));
    }

    @Test
    void shouldCountSuccessfulPlayback() {
        service.playTrack(1);

        assertEquals(1, counterValue("music.playback.operations"));
        assertEquals(1, counterValue("music.playback.success"));
        assertEquals(0, counterValue("music.playback.errors"));
    }

    @Test
    void shouldCountUnavailableTrackAsError() {
        assertThrows(IllegalArgumentException.class, () -> service.playTrack(999));

        assertEquals(1, counterValue("music.playback.operations"));
        assertEquals(0, counterValue("music.playback.success"));
        assertEquals(1, counterValue("music.playback.errors"));
    }

    @Test
    void shouldMeasureEveryPlaybackAttempt() {
        service.playTrack(1);
        assertThrows(IllegalArgumentException.class, () -> service.playTrack(999));

        assertEquals(2, registry.get("music.playback.duration").timer().count());
    }

    private double counterValue(String name) {
        return registry.get(name).counter().count();
    }
}
