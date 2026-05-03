import pygame


class ConfigParams:
    def __init__(self, resolution: tuple, pages):
        self.resolution = resolution
        self.pages = pages


def loadSong(audio_path: str, sheet_path: str, config: ConfigParams) -> None:
    # Initialize pygame and mixer
    pygame.init()
    pygame.mixer.init()

    # Load music
    pygame.mixer.music.load("audio.mp3")
    pygame.mixer.music.play()

    # Target trigger time in milliseconds (e.g., 5 seconds)
    trigger_time: int = 5000
    triggered: bool = False

    clock = pygame.time.Clock()
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # Check if music is playing and time is reached
        if not triggered and pygame.mixer.music.get_pos() >= trigger_time:
            print("Triggered event at 5 seconds!")
            triggered = True

        clock.tick(60)

    pygame.quit()
