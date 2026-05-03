from runner import loadSong, ConfigParams


def main():
    config: ConfigParams = ConfigParams(resolution=(1920, 1080), pages="Pages")
    loadSong("path", "path", config)


if __name__ == "__main__":
    main()
