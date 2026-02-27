from ultralytics import YOLO

# Load YOLO26n
model = YOLO("yolo26n.pt")

# Export to NCNN format
model.export(format="ncnn")

print("NCNN Export Completed Successfully !")