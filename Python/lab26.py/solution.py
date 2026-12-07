import numpy as np

print("=" * 40)
print("       IMAGE DATA PROCESSING TOOL")
print("=" * 40)

arr = np.arange(10, 161, 10).reshape(4, 4)

print("\n--- 1. Original 4x4 Pixel Grid ---")
print(arr)
print("Shape:", arr.shape)
print("Dimensions:", arr.ndim)
print("\n--- 2. Pixel Indexing ---")
print("Top-left pixel [0, 0]:", arr[0, 0])
print("Bottom-right pixel [-1, -1]:", arr[-1, -1])

row = int(input("Enter row index (0-3) to inspect: "))
col = int(input("Enter column index (0-3) to inspect: "))

if 0 <= row < 4 and 0 <= col < 4:
    print(f"Pixel at ({row}, {col}):", arr[row, col])
else:
    print("Invalid row or column index!")

print("\n--- 3. Slicing & Cropping ---")

col_index = int(input("Enter column index (0-3) to extract full column: "))

if 0 <= col_index < 4:
    print(f"Column {col_index} pixels:", arr[:, col_index])
else:
    print("Invalid column index!")

crop = arr[:2, :2].copy()

print("\nCropped Top-Left 2x2 Region:")
print(crop)

brightness = int(input("Enter brightness value to add to cropped patch: "))

crop = crop + brightness

print("Brightened Crop:")
print(crop)

print("Original Image Top-Left [0, 0] Still Unchanged:", arr[0, 0])
print("\n--- 4. Reshaping & Orientation ---")

reshaped = arr.reshape(2, 8)
print("Reshaped (2x8):")
print(reshaped)

print("Transposed (.T):")
print(arr.T)

flattened = arr.flatten()

print("Flattened Back to 1D:", flattened)
print("Flattened Shape:", flattened.shape)

print("=" * 40)