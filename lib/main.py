import argparse
from api import API
from file_writer import FileWriter

def main():
    parser = argparse.ArgumentParser(description="Automation CLI Tool")
    parser.add_argument("--fetch", action="store_true", help="Fetch data from API")
    
    args = parser.parse_args()
    
    if args.fetch:
        api = API("https://jsonplaceholder.typicode.com/posts/1")
        data = api.fetch_data()
        
        title = data.get("title", "No Title found")
        
        writer = FileWriter("api_log")
        filename = writer.write_to_file(f"Fetched Title: {title}")
        
        print(f"Data written to {filename}")
        
if __name__ == "__main__":
    main()