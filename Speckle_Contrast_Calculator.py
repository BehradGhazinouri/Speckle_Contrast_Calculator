import cv2
import numpy as np
import csv
import os

# --- INPUTS ---
folder_path = r'F:\Users\GENERAL\TEMP\Behrad\De-Speckler\Customer result\Andor\RMA\Cropped_TIFFS\NA0.22'
file_name = '1251.tif'

# Crop Coordinates 
x1, y1 = 1117,846
x2, y2 = 1488,1210
# --------------

# Paths
full_path = os.path.join(folder_path, file_name)
name_only = os.path.splitext(file_name)[0] # Extracts '1326'

output_tiff = os.path.join(folder_path, f"{name_only}_crop.tiff")
output_csv = os.path.join(folder_path, f"{name_only}_stats.csv")

# Crop
img = cv2.imread(full_path, cv2.IMREAD_UNCHANGED)

if img is None:
    print(f"Error: Could not find {full_path}")
else:
    roi = img[y1:y2, x1:x2]
    
    # Math
    data = roi.astype(np.float64)
    avg = np.mean(data)
    std = np.std(data)
    contrast = std / avg if avg > 0 else 0
    
    print(f"Speckle Contrast:{contrast*100}%")

    # Save
    cv2.imwrite(output_tiff, roi)
    
    with open(output_csv, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['Metric', 'Value'])
        writer.writerow(['Average', avg])
        writer.writerow(['StdDev', std])
        writer.writerow(['SpeckleContrast', contrast])

    print(f"Done! Created: {name_only}_crop.tiff and {name_only}_stats.csv")
    
    # Show
    cv2.imshow("Check Crop", roi)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
