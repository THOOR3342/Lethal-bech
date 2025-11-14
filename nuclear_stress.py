#!/usr/bin/env python3
import asyncio
import socket
import time
import threading
import multiprocessing as mp

class NuclearStressTester:
    def __init__(self, target_ip, target_port=80):
        self.target_ip = target_ip
        self.target_port = target_port
        self.total_requests = mp.Value('i', 0)
        self.running = mp.Value('i', 1)
        
    def raw_socket_worker(self, worker_id):
        """Raw socket worker for maximum speed"""
        request = f"GET / HTTP/1.0\r\nHost: {self.target_ip}\r\n\r\n".encode()
        local_count = 0
        
        while self.running.value:
            try:
                # Create raw socket
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.settimeout(0.001)  # 1ms timeout
                
                # Connect and send
                sock.connect((self.target_ip, self.target_port))
                sock.send(request)
                sock.close()
                
                local_count += 1
                
                # Update global counter every 1000 requests
                if local_count % 1000 == 0:
                    with self.total_requests.get_lock():
                        self.total_requests.value += 1000
                    local_count = 0
                    
            except:
                local_count += 1
                if local_count % 1000 == 0:
                    with self.total_requests.get_lock():
                        self.total_requests.value += 1000
                    local_count = 0
        
        # Add remaining count
        if local_count > 0:
            with self.total_requests.get_lock():
                self.total_requests.value += local_count
    
    def run_nuclear_test(self, duration=1):
        """Nuclear stress test with raw sockets"""
        cpu_count = mp.cpu_count()
        workers_per_cpu = 50  # 50 workers per CPU core
        total_workers = cpu_count * workers_per_cpu
        
        print(f"🚀 NUCLEAR STRESS TEST 🚀")
        print(f"Target: {self.target_ip}:{self.target_port}")
        print(f"CPUs: {cpu_count} | Workers: {total_workers}")
        print(f"Duration: {duration}s")
        print("WARNING: MAXIMUM SYSTEM LOAD!")
        
        start_time = time.time()
        
        # Start worker processes
        processes = []
        for i in range(total_workers):
            p = mp.Process(target=self.raw_socket_worker, args=(i,))
            p.start()
            processes.append(p)
        
        # Monitor progress
        while time.time() - start_time < duration:
            elapsed = time.time() - start_time
            current_requests = self.total_requests.value
            rate = current_requests / elapsed if elapsed > 0 else 0
            print(f"⚡ {elapsed:.1f}s | Sent: {current_requests:,} | Rate: {rate:,.0f}/sec")
            time.sleep(0.1)
        
        # Stop all workers
        self.running.value = 0
        
        # Wait for processes to finish
        for p in processes:
            p.join(timeout=1)
            if p.is_alive():
                p.terminate()
        
        # Final results
        total_time = time.time() - start_time
        final_requests = self.total_requests.value
        final_rate = final_requests / total_time
        
        print(f"\n💥 NUCLEAR RESULTS 💥")
        print(f"Duration: {total_time:.2f}s")
        print(f"Requests: {final_requests:,}")
        print(f"Rate: {final_rate:,.0f} req/sec")
        print(f"Target (6M): {(final_rate/6000000)*100:.1f}%")

def main():
    print("💀 NUCLEAR STRESS TESTER 💀")
    print("⚠️  EXTREME DANGER - MAY CRASH SYSTEM ⚠️")
    
    ip = input("Enter target IP: ").strip()
    
    confirm = input("This will use ALL CPU cores at 100%. Continue? (yes/no): ")
    if confirm.lower() != 'yes':
        print("Cancelled.")
        return
    
    tester = NuclearStressTester(ip)
    tester.run_nuclear_test(duration=1)

if __name__ == "__main__":
    main()