import dataInterface
import hawkEyeInterface
import asyncio

class Launcher:

    hawk = None
    data = None

    def __init__(self):
        hawk = hawkEyeInterface.hawkEyeInterface()

    def ui(self):
        pass

if __name__ == "__main__":
    # asyncio.run(main())
    pass