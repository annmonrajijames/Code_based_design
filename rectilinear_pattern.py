import cadquery as cq
import math

# Parameters
first_len = 5.0    # length of the first segment (mm)
second_len = 5.0   # length of the second segment (mm)
third_len = 5.0    # length of the third segment (mm)
fourth_len = 5.0   # length of the fourth segment (mm)
angle1_deg = 45.0  # first segment angle relative to X-axis
angle3_deg = 225.0 # third segment angle relative to X-axis

# Compute deltas
angle1_rad = math.radians(angle1_deg)
dx1 = first_len * math.cos(angle1_rad)
dy1 = first_len * math.sin(angle1_rad)

angle3_rad = math.radians(angle3_deg)
dx3 = third_len * math.cos(angle3_rad)
dy3 = third_len * math.sin(angle3_rad)

# Build the three connected segments starting at the origin
result = (
    cq.Workplane("XY")
      .moveTo(0, 0)
      .line(dx1, dy1)          # 5 mm at 45° to X-axis
      .line(second_len, 0)     # 5 mm at 0° (along X-axis)
      .line(dx3, dy3)          # 5 mm at 225° to X-axis
  .line(fourth_len, 0)     # 5 mm at 0° (along X-axis)
      .wire()                  # make an explicit wire from the segments
)

# Show in CQ-Editor if available (avoid NameError in plain Python)
if 'show_object' in globals():
  show_object(result)  # provided by CQ-Editor
