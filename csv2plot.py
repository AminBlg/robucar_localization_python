import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.colors import Normalize

def plot_odometry(csv_file, title='2D Odometry Path with Time Gradient'):
    # Read the CSV file
    df = pd.read_csv(csv_file)
    
    # Check for required columns
    if 'pos_x' not in df.columns or 'pos_y' not in df.columns or 'timestamp_ns' not in df.columns:
        raise ValueError("CSV must contain 'timestamp_ns', 'pos_x', and 'pos_y' columns.")
    
    # Sort by timestamp_ns to ensure chronological order
    df = df.sort_values('timestamp_ns')
    
    # Normalize timestamp_ns for the color gradient
    color_values = df['timestamp_ns']
    norm = Normalize(vmin=color_values.min(), vmax=color_values.max())
    
    # Choose a colormap (gradient from early to late, e.g., blue to red)
    cmap = plt.get_cmap('viridis')  # Alternatives: 'viridis', 'coolwarm', 'plasma' etc.
    
    # Create the plot
    plt.figure(figsize=(10, 6))
    scatter = plt.scatter(df['pos_x'], df['pos_y'], c=color_values, cmap=cmap, norm=norm, s=10)
    
    # Add colorbar to show time progression
    cbar = plt.colorbar(scatter)
    cbar.set_label('Timestamp (ns)')
    
    # Labels and title
    #plt.xlim(-20, 5)
    #plt.ylim(-20, 17)
    plt.axis('equal')
    plt.gca().set_aspect('equal', adjustable='datalim')
    plt.xlabel('X Position')
    plt.ylabel('Y Position')
    plt.title(title)
    
    # Show the plot
    plt.grid(True)
    plt.show()

    
def plot_odometry2(df, title='2D Odometry Path with Time Gradient'):
    # Read the CSV file
    #df = pd.read_csv(csv_file)
    
    # Check for required columns
    if 'pos_x' not in df.columns or 'pos_y' not in df.columns or 'timestamp_ns' not in df.columns:
        raise ValueError("CSV must contain 'timestamp_ns', 'pos_x', and 'pos_y' columns.")
    
    # Sort by timestamp_ns to ensure chronological order
    df = df.sort_values('timestamp_ns')
    
    # Normalize timestamp_ns for the color gradient
    color_values = df['timestamp_ns']
    norm = Normalize(vmin=color_values.min(), vmax=color_values.max())
    
    # Choose a colormap (gradient from early to late, e.g., blue to red)
    cmap = plt.get_cmap('viridis')  # Alternatives: 'viridis', 'coolwarm', 'plasma' etc.
    
    # Create the plot
    plt.figure(figsize=(10, 6))
    scatter = plt.scatter(df['pos_x'], df['pos_y'], c=color_values, cmap=cmap, norm=norm, s=10)
    
    # Add colorbar to show time progression
    cbar = plt.colorbar(scatter)
    cbar.set_label('Timestamp (ns)')
    
    # Labels and title
    #plt.xlim(-20, 5)
    #plt.ylim(-20, 17)
    plt.axis('equal')
    plt.gca().set_aspect('equal', adjustable='datalim')
    plt.xlabel('X Position')
    plt.ylabel('Y Position')
    plt.title(title)
    
    # Show the plot
    plt.grid(True)
    plt.show()

if __name__ == "__main__":
    import sys
    if len(sys.argv) != 2:
        print("Usage: python odometry_plot.py <csv_file.csv>")
        sys.exit(1)
    
    csv_file = sys.argv[1]
    plot_odometry(csv_file)
