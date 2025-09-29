import cadquery as cq
import math

# Parameters
first_len = 5.0   # length of the first segment (mm)
second_len = 5.0  # length of the second segment (mm)
angle_deg = 45.0  # first segment angle relative to X-axis

# Compute deltas for the 45° segment
angle_rad = math.radians(angle_deg)
dx1 = first_len * math.cos(angle_rad)
dy1 = first_len * math.sin(angle_rad)

# Build the two connected segments starting at the origin
result = (
    cq.Workplane("XY")
      .moveTo(0, 0)
      .line(dx1, dy1)          # 5 mm at 45° to X-axis
      .line(second_len, 0)     # then extend 5 mm at 0° (along X-axis)
      .wire()                  # make an explicit wire from the segments
)

# Show in CQ-Editor if available (avoid NameError in plain Python)
if 'show_object' in globals():
  show_object(result)  # provided by CQ-Editor
