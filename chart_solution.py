import re
from datetime import datetime
from bokeh.plotting import figure, show, output_file
from bokeh.models import DatetimeTickFormatter, HoverTool, BasicTicker, DatetimeTicker
import pandas as pd

def parse_data_file(filename):
    """
    Parse file soal_chart_bokeh.txt untuk mengekstrak timestamp dan speed data sender
    """
    timestamps = []
    speeds = []
    
    try:
        with open(filename, 'r') as file:
            content = file.read()
            
        # Split berdasarkan separator ========================================
        sessions = content.split('========================================')
        
        for session in sessions:
            if not session.strip():
                continue
                
            lines = session.strip().split('\n')
            timestamp_str = None
            sender_speed = None
            
            # Cari timestamp
            for line in lines:
                if line.startswith('Timestamp:'):
                    timestamp_str = line.replace('Timestamp:', '').strip()
                    break
            
            # Cari data sender speed (bisa dalam Mbits/sec atau Kbits/sec)
            for line in lines:
                if 'sender' in line:
                    # Cek untuk Mbits/sec
                    match_mbits = re.search(r'(\d+\.?\d*)\s+Mbits/sec.*sender', line)
                    if match_mbits:
                        sender_speed = float(match_mbits.group(1))
                        break
                    
                    # Cek untuk Kbits/sec dan konversi ke Mbits
                    match_kbits = re.search(r'(\d+\.?\d*)\s+Kbits/sec.*sender', line)
                    if match_kbits:
                        sender_speed = float(match_kbits.group(1)) / 1000  # Konversi Kbits ke Mbits
                        break
            
            # Jika kedua data ditemukan, tambahkan ke list
            if timestamp_str and sender_speed is not None:
                try:
                    timestamp = datetime.strptime(timestamp_str, '%Y-%m-%d %H:%M:%S')
                    timestamps.append(timestamp)
                    speeds.append(sender_speed)
                    print(f"Data berhasil diparsing: {timestamp_str} -> {sender_speed} Mbps")
                except ValueError as e:
                    print(f"Error parsing timestamp {timestamp_str}: {e}")
                    continue
            else:
                if timestamp_str:
                    print(f"Warning: Timestamp ditemukan tapi speed tidak ditemukan untuk: {timestamp_str}")
                if sender_speed is not None:
                    print(f"Warning: Speed ditemukan tapi timestamp tidak ditemukan: {sender_speed} Mbps")
    
    except FileNotFoundError:
        print(f"File {filename} tidak ditemukan!")
        return [], []
    except Exception as e:
        print(f"Error reading file: {e}")
        return [], []
    
    return timestamps, speeds

def filter_hourly_data(timestamps, speeds):
    """
    Filter data sehingga setiap jam hanya ada 1 data
    Mengambil data pertama di setiap jam
    """
    if not timestamps:
        return [], []
    
    # Buat DataFrame untuk memudahkan filtering
    df = pd.DataFrame({
        'timestamp': timestamps,
        'speed': speeds
    })
    
    # Buat kolom jam untuk grouping
    df['hour'] = df['timestamp'].dt.floor('H')
    
    # Ambil data pertama di setiap jam
    hourly_df = df.groupby('hour').first().reset_index()
    
    return hourly_df['timestamp'].tolist(), hourly_df['speed'].tolist()

def create_line_chart(timestamps, speeds, output_filename='speed_chart.html'):
    """
    Membuat line chart menggunakan Bokeh dengan tampilan yang rapi
    """
    if not timestamps or not speeds:
        print("Tidak ada data untuk ditampilkan!")
        return
    
    # Set output file
    output_file(output_filename)
    
    # Buat figure dengan spesifikasi yang diminta dan styling yang lebih baik
    p = figure(
        title="Testing Jaringan",           # Judul grafik seperti contoh
        x_axis_label="DATE TIME",           # Label x-axis
        y_axis_label="Speed (Mbps)",        # Label y-axis
        x_axis_type='datetime',             # Tipe x-axis datetime
        width=1200,                         # Lebih lebar untuk menampilkan lebih banyak data
        height=500,
        toolbar_location="above",
        background_fill_color="white",
        border_fill_color="white"
    )
    
    # Tambahkan grid yang lebih detail seperti pada gambar
    p.grid.grid_line_alpha = 0.4
    p.grid.grid_line_color = "#d3d3d3"
    p.grid.grid_line_width = 1
    
    # Tambahkan minor grid untuk detail lebih halus
    p.grid.minor_grid_line_color = "#f0f0f0"
    p.grid.minor_grid_line_alpha = 0.5
    p.ygrid.minor_grid_line_color = "#f0f0f0"
    p.ygrid.minor_grid_line_alpha = 0.3
    
    # Tambahkan hover tool untuk interaktivitas
    hover = HoverTool(tooltips=[
        ("Date", "@x{%m/%d/%Y %H:%M:%S}"),
        ("Speed", "@y{0.00} Mbps")
    ], formatters={'@x': 'datetime'})
    p.add_tools(hover)
    
    # Tambahkan line chart dengan styling yang lebih baik
    p.line(timestamps, speeds, line_width=2, color='#1f77b4', alpha=1.0)
    p.circle(timestamps, speeds, size=4, color='#1f77b4', alpha=1.0)
    
    # Set ticker untuk x-axis agar menampilkan lebih banyak tanggal
    # Tentukan interval berdasarkan rentang data
    if len(timestamps) > 1:
        time_range = timestamps[-1] - timestamps[0]
        total_hours = time_range.total_seconds() / 3600
        
        # Atur jumlah ticks berdasarkan rentang waktu
        if total_hours <= 24:  # Kurang dari 1 hari
            desired_num_ticks = 12  # Setiap 2 jam
        elif total_hours <= 168:  # Kurang dari 1 minggu  
            desired_num_ticks = 24  # Setiap beberapa jam
        else:  # Lebih dari 1 minggu
            desired_num_ticks = 20  # Distribusi merata
        
        p.xaxis.ticker.desired_num_ticks = desired_num_ticks
    
    # Format x-axis untuk menampilkan tanggal yang rapi dan kompak
    p.xaxis.formatter = DatetimeTickFormatter(
        microseconds=["%m/%d/%Y\n%H:%M"],
        milliseconds=["%m/%d/%Y\n%H:%M"],
        seconds=["%m/%d/%Y\n%H:%M"],
        minsec=["%m/%d/%Y\n%H:%M"],
        minutes=["%m/%d/%Y\n%H:%M"],
        hourmin=["%m/%d/%Y\n%H:%M"],
        hours=["%m/%d/%Y\n%H:%M"],
        days=["%m/%d/%Y\n%H:%M"],
        months=["%m/%d/%Y"],
        years=["%m/%d/%Y"]
    )
    
    # Rotasi label x-axis dan atur ukuran font untuk keterbacaan optimal
    p.xaxis.major_label_orientation = 45
    p.xaxis.major_label_text_font_size = "9pt"  # Font lebih kecil agar muat lebih banyak
    p.yaxis.major_label_text_font_size = "10pt"
    
    # Styling judul dan label
    p.title.text_font_size = "14pt"
    p.title.align = "center"
    p.title.text_color = "black"
    p.xaxis.axis_label_text_font_size = "11pt"
    p.yaxis.axis_label_text_font_size = "11pt"
    
    # Set y-axis untuk menampilkan grid horizontal yang rapi
    if speeds:
        max_speed = max(speeds)
        p.y_range.start = 0
        p.y_range.end = max_speed * 1.1
        
        # Atur jumlah tick di y-axis untuk grid yang rapi
        p.yaxis.ticker.desired_num_ticks = 8
    
    # Styling border
    p.outline_line_color = "black"
    p.outline_line_width = 1
    
    # Tampilkan chart
    show(p)
    print(f"Chart berhasil dibuat dan disimpan sebagai {output_filename}")

def main():
    """
    Fungsi utama untuk menjalankan program
    """
    filename = 'soal_chart_bokeh.txt'
    
    print("Membaca dan parsing data...")
    timestamps, speeds = parse_data_file(filename)
    
    if not timestamps:
        print("Tidak ada data yang berhasil diparsing!")
        return
    
    print(f"Data berhasil diparsing: {len(timestamps)} entries")
    
    print("Filtering data per jam...")
    hourly_timestamps, hourly_speeds = filter_hourly_data(timestamps, speeds)
    
    print(f"Data setelah filtering per jam: {len(hourly_timestamps)} entries")
    
    print("Membuat line chart...")
    create_line_chart(hourly_timestamps, hourly_speeds)
    
    # Print sample data untuk verifikasi
    print("\nSample data:")
    for i in range(min(5, len(hourly_timestamps))):
        print(f"{hourly_timestamps[i]} -> {hourly_speeds[i]} Mbps")

if __name__ == "__main__":
    main()