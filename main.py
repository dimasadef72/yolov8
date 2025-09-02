from ultralytics import YOLO

# Load a model
model = YOLO("yolov8n.pt")  # load an official model
#model = YOLO("path/to/best.pt")  # load a custom model

# Predict with the model
#results = model("https://ultralytics.com/images/bus.jpg")  # predict on an image
#results = model("path/to/your/image.jpg")  # predict on an image
#results = model("path/to/your/video.mp4")  # predict on a video
results = model(source=0,show=True)  # predict on webcam (source=0)

# Access the results
for result in results:
    xywh = result.boxes.xywh  # center-x, center-y, width, height
    xywhn = result.boxes.xywhn  # normalized
    xyxy = result.boxes.xyxy  # top-left-x, top-left-y, bottom-right-x, bottom-right-y
    xyxyn = result.boxes.xyxyn  # normalized
    names = [result.names[cls.item()] for cls in result.boxes.cls.int()]  # class name of each box
    confs = result.boxes.conf  # confidence score of each box
    
    # Save result with bounding boxes
    result.save(filename='result.jpg')
    print("Result saved as result.jpg")