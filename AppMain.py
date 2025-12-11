from ColorDetector import ColorDetector
from ObjectFinder import ObjectFinder
from CameraProcessor import CameraProcessor

class AppMain:
    def __init__(self):
        self.detector = ColorDetector()
        self.finder = ObjectFinder()
        self.processor = CameraProcessor(self.detector,self.finder)

    def run(self):
        print("Starting Color Detection App...")
        self.processor.run()
