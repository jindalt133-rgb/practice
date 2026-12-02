import requests
from multiprocessing import Pool
import time

# Function that will test the API
def test_api(url):
    try:
        start = time.time()
        response = requests.get(url, timeout=5)
        latency = round((time.time() - start) * 1000, 2)   # in milliseconds
        
        print(f"✅ Status: {response.status_code} | Latency: {latency}ms")
        return response.status_code == 200
        
    except Exception as e:
        print(f"❌ Failed: {e}")
        return False


# Main Execution
if __name__ == "__main__":
    API_URL = "https://jsonplaceholder.typicode.com/posts/1"
    
    print("🚀 Starting API Load Test...\n")
    
    # Number of parallel requests
    num_requests = 20
    
    start_time = time.time()
    
    # Create a pool of processes
    with Pool(processes=5) as pool:          # 5 processes running in parallel
        results = pool.map(test_api, [API_URL] * num_requests)
    
    total_time = round(time.time() - start_time, 2)
    
    success = sum(results)
    
    print("\n" + "="*50)
    print("✅ TEST COMPLETED")
    print("="*50)
    print(f"Total Requests : {num_requests}")
    print(f"Successful     : {success}")
    print(f"Failed         : {num_requests - success}")
    print(f"Total Time     : {total_time} seconds")
    print(f"Requests/sec   : {round(num_requests / total_time, 2)}")
    print("="*50)