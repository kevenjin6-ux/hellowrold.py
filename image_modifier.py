import sys
import os
import random

def read_ppm(filename):
    
    print(f"Reading the file: {filename}")
    
    try:
        with open(filename, 'r') as f:
            lines = f.readlines()
        
        
        clean_lines = []
        for line in lines:
            line = line.strip()
            if line.startswith('#'):
                continue
            if line:
                clean_lines.append(line)
        
        
        if clean_lines[0] != 'P3':
            print("Error Only P3 format PPM files are supported")
            return None, None, None, None
        
        print("Confirmation format P3")
        
        
        wh = clean_lines[1].split()
        width = int(wh[0])
        height = int(wh[1])
        max_color = int(clean_lines[2])
        
        print(f"image size: {width}x{height}")
        print(f"Maximum color value: {max_color}")
        
        
        pixels = []
        for line in clean_lines[3:]:
            values = line.split()
            for val in values:
                pixels.append(int(val))
        
        
        image = []
        idx = 0
        for y in range(height):
            row = []
            for x in range(width):
                if idx + 2 < len(pixels):
                    r = pixels[idx]
                    g = pixels[idx + 1]
                    b = pixels[idx + 2]
                    row.append([r, g, b])
                    idx += 3
            image.append(row)
        
        print(f"Successfully read the image")
        return image, width, height, max_color
        
    except Exception as e:
        print(f"read error {e}")
        return None, None, None, None

def write_ppm(filename, image, width, height, max_color):
  
    print(f"saving: {filename}")
    
    try:
        with open(filename, 'w') as f:
            f.write("P3\n")
            f.write(f"{width} {height}\n")
            f.write(f"{max_color}\n")
            
            count = 0
            for y in range(height):
                for x in range(width):
                    r, g, b = image[y][x]
                    f.write(f"{r} {g} {b} ")
                    count += 1
                    if count % 5 == 0:
                        f.write("\n")
            if count % 5 != 0:
                f.write("\n")
        
        print(f"saving sucessfully")
        return True
    except Exception as e:
        print(f"saving wrong: {e}")
        return False

def flip_vertical(image, height, width):
    
    print("It is flipping vertically")
    new_image = []
    for y in range(height-1, -1, -1):
        new_row = []
        for x in range(width):
            new_row.append(image[y][x].copy())
        new_image.append(new_row)
    print("Vertical flipping completed")
    return new_image

def flip_horizontal(image, height, width):
    print("It is flipping horizontally.")
    new_image = []
    for y in range(height):
        new_row = []
        for x in range(width-1, -1, -1):
            new_row.append(image[y][x].copy())
        new_image.append(new_row)
    print("Horizontal flipping completed")
    return new_image

def remove_red(image, height, width):
   
    print("Removing the red color")
    new_image = []
    for y in range(height):
        new_row = []
        for x in range(width):
            r, g, b = image[y][x]
            new_row.append([0, g, b])
        new_image.append(new_row)
    print("The red has been removed")
    return new_image

def remove_green(image, height, width):
    print("Removing the green color")
    new_image = []
    for y in range(height):
        new_row = []
        for x in range(width):
            r, g, b = image[y][x]
            new_row.append([r, 0, b])
        new_image.append(new_row)
    print("The green has been removed")
    return new_image

def remove_blue(image, height, width):
    print("Removing the blue color")
    new_image = []
    for y in range(height):
        new_row = []
        for x in range(width):
            r, g, b = image[y][x]
            new_row.append([r, g, 0])
        new_image.append(new_row)
    print("The blue has been removed")
    return new_image

def negate_colors(image, height, width, max_color):
    print("The color is being reversed")
    new_image = []
    for y in range(height):
        new_row = []
        for x in range(width):
            r, g, b = image[y][x]
            new_r = max_color - r
            new_g = max_color - g
            new_b = max_color - b
            new_row.append([new_r, new_g, new_b])
        new_image.append(new_row)
    print("The color inversion is completed")
    return new_image

def high_contrast(image, height, width, max_color):
    print("High contrast is being applied")
    new_image = []
    threshold = max_color // 2
    for y in range(height):
        new_row = []
        for x in range(width):
            r, g, b = image[y][x]
            avg = (r + g + b) // 3
            if avg > threshold:
                new_r = new_g = new_b = max_color
            else:
                new_r = new_g = new_b = 0
            new_row.append([new_r, new_g, new_b])
        new_image.append(new_row)
    print("High contrast completed")
    return new_image

def random_noise(image, height, width, max_color):
    print("Adding random noise...")
    new_image = []
    for y in range(height):
        new_row = []
        for x in range(width):
            r, g, b = image[y][x]
         
            new_r = r + random.randint(-30, 30)
            new_g = g + random.randint(-30, 30)
            new_b = b + random.randint(-30, 30)
            
         
            new_r = max(0, min(max_color, new_r))
            new_g = max(0, min(max_color, new_g))
            new_b = max(0, min(max_color, new_b))
            
            new_row.append([new_r, new_g, new_b])
        new_image.append(new_row)
    print("Random noise has been added successfully")
    return new_image

def grayscale(image, height, width):

    print("Converting to grayscale...")
    new_image = []
    for y in range(height):
        new_row = []
        for x in range(width):
            r, g, b = image[y][x]
            gray = (r + g + b) // 3
            new_row.append([gray, gray, gray])
        new_image.append(new_row)
    print("Grayscale conversion completed")
    return new_image

def horizontal_blur(image, height, width):
    print("Horizontal blur is being applied")
    new_image = []
    for y in range(height):
        new_row = []
        for x in range(width):
            left_x = max(0, x-1)
            right_x = min(width-1, x+1)
            
            r_sum = g_sum = b_sum = 0
            count = 0
            
            for nx in [left_x, x, right_x]:
                r, g, b = image[y][nx]
                r_sum += r
                g_sum += g
                b_sum += b
                count += 1
            
            new_r = r_sum // count
            new_g = g_sum // count
            new_b = b_sum // count
            
            new_row.append([new_r, new_g, new_b])
        new_image.append(new_row)
    print("Horizontal fuzzy completion")
    return new_image

def main():
    print("=" * 50)
    print("PPM image processing program")
    print("=" * 50)
    

    if len(sys.argv) > 1:
        input_file = sys.argv[1]
    else:
        input_file = input("Please enter the PPM file name: ")

    if not os.path.exists(input_file):
        print(f"file does not exist: {input_file}")
        return
    

    image, width, height, max_color = read_ppm(input_file)
    if image is None:
        print("Cannot read the image")
        return
    

    base_name = input_file.replace('.ppm', '')
    if '/' in base_name:
        base_name = base_name.split('/')[-1]
    
    print(f"\nStart processing the image")
    
    #1
    print(f"\n1. Handle vertical flipping")
    new_image = flip_vertical(image, height, width)
    write_ppm(f"{base_name}_flip_vertical.ppm", new_image, width, height, max_color)
    
    # 2
    print(f"\n2. Handle horizontal flipping")
    new_image = flip_horizontal(image, height, width)
    write_ppm(f"{base_name}_flip_horizontal.ppm", new_image, width, height, max_color)
    
    # 3
    print(f"\n3. Remove the red color")
    new_image = remove_red(image, height, width)
    write_ppm(f"{base_name}_remove_red.ppm", new_image, width, height, max_color)
    
    # 4
    print(f"\n4. Handle the removal of green")
    new_image = remove_green(image, height, width)
    write_ppm(f"{base_name}_remove_green.ppm", new_image, width, height, max_color)
    
    # 5
    print(f"\n5. Handle the removal of blue")
    new_image = remove_blue(image, height, width)
    write_ppm(f"{base_name}_remove_blue.ppm", new_image, width, height, max_color)
    
    # 6
    print(f"\n6. Reverse the color")
    new_image = negate_colors(image, height, width, max_color)
    write_ppm(f"{base_name}_negate_colors.ppm", new_image, width, height, max_color)
    
    # 7
    print(f"\n7. Handle high contrast")
    new_image = high_contrast(image, height, width, max_color)
    write_ppm(f"{base_name}_high_contrast.ppm", new_image, width, height, max_color)
    
    # 8
    print(f"\n8. Dealing with random noise")
    new_image = random_noise(image, height, width, max_color)
    write_ppm(f"{base_name}_random_noise.ppm", new_image, width, height, max_color)
    
    # 9
    print(f"\n9. Process gray-scale transformation")
    new_image = grayscale(image, height, width)
    write_ppm(f"{base_name}_grayscale.ppm", new_image, width, height, max_color)
    
    # 10
    print(f"\n10. Processing level ambiguity")
    new_image = horizontal_blur(image, height, width)
    write_ppm(f"{base_name}_horizontal_blur.ppm", new_image, width, height, max_color)
    
    print("\n" + "=" * 50)
    print("All processing completed!")
    print("Generated file")
    operations = [
        "flip_vertical", "flip_horizontal", 
        "remove_red", "remove_green", "remove_blue",
        "negate_colors", "high_contrast", "random_noise",
        "grayscale", "horizontal_blur"
    ]
    
    for op in operations:
        filename = f"{base_name}_{op}.ppm"
        if os.path.exists(filename):
            size = os.path.getsize(filename)
            print(f"  {filename} ({size} 字节)")

if __name__ == "__main__":
    main()
            