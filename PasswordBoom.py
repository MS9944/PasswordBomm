import threading
import pyfiglet
import password_flood_module
from concurrent.futures import ThreadPoolExecutor, as_completed

if __name__ == '__main__':
    # 读取IP列表
    with open('ip.txt', 'rb') as f:
        file = f.read().decode('utf-8')
    iplist = file.split('\n')
    # 过滤空行
    iplist = [ip for ip in iplist if ip.strip()]
    
    # 打印标题
    result = pyfiglet.figlet_format("PassWorld BOOM!!")
    print(result)
    print('[*]密码爆破开始!')
    print(f'[*]共发现 {len(iplist)} 个目标IP')
    
    # 方式1：使用线程池并发处理多个IP
    with ThreadPoolExecutor(max_workers=10) as executor:
        # 提交所有任务
        futures = {executor.submit(password_flood_module.start, ip): ip for ip in iplist}
        
 