from CREATION_DATA.setup import *
from CREATION_DATA.data import *
# SRC CHO ANH EM THAM KHẢO NẾU MUỐN THÊM AUTO GIẢI CAPTCHA THÌ CÓ THỂ LIÊN HỆ ADMIN !
lock = threading.Lock()
dem = 0

def TIKTOK(account):
    current_dir = os.path.dirname(os.path.abspath(__file__))
    save_dir = os.path.join(current_dir, "TIKTOK_ACCOUNT")
    os.makedirs(save_dir, exist_ok=True)
    path_account = os.path.join(save_dir, account)
    return path_account

def START_TIKTOK(thread_id, sltt):
    global dem
    while True:
        if dem >= sltt:
            return
        otp_code = 0
        print(f'{RESET}Luồng {thread_id+1} {GREEN}Open Chrome ')
        driver = SELENIUM_REG(thread_id)
        wait = WebDriverWait(driver, 25)  # 10 giây timeout
        pass_tiktok = "RcEd33dp@vdj"
        with lock:
            print(f'{RESET}Luồng {thread_id+1} {YELLOW}Đang Nhập {GREEN}Month{RED}/{GREEN}Day{RED}/{GREEN}Year{YELLOW}...')
        Month_Day_Year(driver)
        with lock:
            print(f'{RESET}Luồng {thread_id+1} {YELLOW}Đang Tạo Mail Ảo...                                                                         ')
        oaoaoa = mail_tm()
        mail = oaoaoa[0]
        pass_mail = oaoaoa[1]
        token = oaoaoa[2]
        # Nhập Email Vào
        with lock: 
            print(f'{RESET}Luồng {thread_id+1} {YELLOW}Đang Nhập Email {GREEN}{mail}')
        input_field = driver.find_element(By.NAME, "email")
        send_keys_human_like(input_field, mail)
        # Nhập Password Vào
        with lock: 
            print(f'{RESET}Luồng {thread_id+1} {YELLOW}Đang Nhập Password TikTok {GREEN}{pass_tiktok}')
        password_input = driver.find_element(By.XPATH, "//input[@type='password' and @placeholder='Password']")
        send_keys_human_like(password_input, pass_tiktok)
        sleep(1)
        #   Cuộn tới phần tử back
        back_btn = driver.find_element(By.XPATH, "//div[@data-e2e='back-btn']")
        driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", back_btn)
        # Click Nút send-code
        driver.find_element(By.XPATH, "//button[@data-e2e='send-code-button']").click()
        captcha_type = None
        try:
            WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, "img.cap-h-\\[170px\\]")))
            captcha_type = "rotate"
        except TimeoutException:
            try:
                WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, "img.cap-rounded-lg")))
                captcha_type = "two_object"
            except TimeoutException:
                captcha_type = None
        if captcha_type == "rotate" or captcha_type == "two_object":
            input(f'{RESET}Luồng {thread_id+1} {RED}Vui lòng giải Captcha Bằng Tay Xong Thì Nhấn Enter Để Tiếp Tục Hoặc Liên Hệ {GREEN}ADMIN {RED}Để Thêm Phần Auto Giải Captcha !')
        else:
            print(f"{RESET}Luồng {thread_id+1} {RED}Không phát hiện captcha nào !")
        with lock:
            print(f"{RESET}Luồng {thread_id+1} {YELLOW}Đang Chờ Mã 6-digit code...                                                     ")
        while True:
            sleep(5)
            resp = requests.get(f"https://api.mail.tm//messages", headers={"Authorization": f"Bearer {token}"}).json()
            if resp["hydra:totalItems"] == 0:
                otp_code += 1
                if otp_code >= 60:
                    print(f'{RESET}Luồng {thread_id+1} {RED}No Otp !')
                    driver.close()
                    return
                else:
                    print(f'{RESET}Luồng {thread_id+1} {CYAN}Chưa Có Mã Otp Lần Thứ {YELLOW}{otp_code} {RED}!')
                    continue
            else:
                found_code = False
                for msg in resp["hydra:member"]:
                    subject = msg["subject"]
                    sender = msg["from"]["address"]
                    match = re.search(r'\b\d{6}\b', subject)
                    if match:
                        found_code = True
                        code = match.group(0)
                        break
                if found_code:
                    break
        with lock:
            print(f'{RESET}Luồng {thread_id+1} {YELLOW}Đang Nhập 6-digit code...                                                                           ', end='\r')
        code_input = driver.find_element(By.XPATH, "//input[@type='text' and @placeholder='Enter 6-digit code']")
        send_keys_human_like(code_input, code)
        driver.find_element(By.XPATH, "//button[@type='submit' and contains(text(), 'Next')]").click()
        now = datetime.now()
        formatted = now.strftime("%d-%m-%Y - %H:%M:%S")
        try:
            wait.until(EC.element_to_be_clickable((By.XPATH, "//div[text()='Skip' and @tabindex='0']"))).click()
            with lock:
                profile_link = WebDriverWait(driver, 20).until(EC.presence_of_element_located((By.CSS_SELECTOR, 'a[data-e2e="nav-profile"]')))
                user_profile = profile_link.get_attribute('href')
                username = user_profile.split('/@')[1].split('?')[0]
                cookies = driver.get_cookies()
                cookie_string = "; ".join([f"{cookie['name']}={cookie['value']}" for cookie in cookies])
            with lock:
                print(f'{RESET}Luồng {thread_id+1} {GREEN}ACCOUNT CREATION SUCCESSFULLY.\n{RESET}EMAIL: {YELLOW}{mail}{RED}|{RESET}PASSWORD EMAIL: {YELLOW}{pass_mail}{RED}|{RESET}USERNAME: {YELLOW}{username}{RED}|{RESET}PASSWORD TIKTOK: {YELLOW}{pass_tiktok}{RED}|{GREEN}COOKIE: {BLUE}{cookie_string}{RED}|{RESET}TIME: {CYAN}{formatted}')
            dem += 1
            driver.get(f'https://www.tiktok.com/@{username}')
            try:
                print(f'{RESET}Luồng {thread_id+1} {YELLOW}Check Captcha Úp Avata...          ')
                captcha_img = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, "img.cap-h-\\[170px\\]")))
                input(f'{RESET}Luồng {thread_id+1} {RED}Vui lòng giải Captcha Bằng Tay Xong Thì Nhấn Enter Để Tiếp Tục Hoặc Liên Hệ {GREEN}ADMIN {RED}Để Thêm Phần Auto Giải Captcha !')
            except TimeoutException as e:
                pass
            # Phần Up Avata 
            print(f'{RESET}Luồng {thread_id+1} {YELLOW}Tiến Hành Úp Avata...          ')
            cc_avata = False
            up_avata = upavata(driver)
            if up_avata == True:
                print(f'{RESET}Luồng {thread_id+1} {GREEN}Đã Up Avata TikTok. Chờ Avata Hiển Thị !')
                for k in range(5):
                    sleep(5)
                    driver.refresh()
                    if is_avatar_uploaded(driver):
                        print(f'{RESET}Luồng {thread_id+1} {GREEN}Đã Up Avata TikTok Và Hiển Thị Thành Công.')
                        account = TIKTOK("TIKTOK_ACCOUNT.txt")
                        with open(account, "a", encoding='utf-8') as avata:
                            avata.write(f"{username}|{pass_tiktok}|{mail}|{pass_mail}|{cookie_string}\n")
                        cc_avata = True
                        sleep(5)
                        break
                    else:
                        print(f'{RESET}Luồng {thread_id+1} {CYAN}Đang Refresh Avata...')
                        try:
                            captcha_img = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, "img.cap-h-\\[170px\\]")))
                            input(f'{RESET}Luồng {thread_id+1} {RED}Vui lòng giải Captcha Bằng Tay Xong Thì Nhấn Enter Để Tiếp Tục Hoặc Liên Hệ {GREEN}ADMIN {RED}Để Thêm Phần Auto Giải Captcha !')
                            # Phần Up Avata 
                            up_avata = upavata(driver)
                            if up_avata == True:
                                print(f'{RESET}Luồng {thread_id+1} {GREEN}Đã Up Avata TikTok. Chờ Avata Hiển Thị !')
                            else:
                                print(f'{RESET}Luồng {thread_id+1} {RED}Đã Up Avata TikTok Thất Bại !')
                                account_kk = TIKTOK("TIKTOK_NOAVATA.txt")
                                with open(account_kk, "a", encoding='utf-8') as no_avata:
                                    no_avata.write(f"{username}|{pass_tiktok}|{mail}|{pass_mail}|{cookie_string}\n")
                        except TimeoutException as e:
                            pass
                if cc_avata != True:
                    dem -= 1
                    account_kk = TIKTOK("TIKTOK_NOAVATA.txt")
                    with open(account_kk, "a", encoding='utf-8') as no_avata:
                        no_avata.write(f"{username}|{pass_tiktok}|{mail}|{pass_mail}|{cookie_string}\n")
                else:
                    pass
            else:
                dem -= 1
                print(f'{RESET}Luồng {thread_id+1} {RED}Đã Up Avata TikTok Thất Bại !')
                account_kk = TIKTOK("TIKTOK_NOAVATA.txt")
                with open(account_kk, "a", encoding='utf-8') as no_avata:
                    no_avata.write(f"{username}|{pass_tiktok}|{mail}|{pass_mail}|{cookie_string}\n")
            # Sau khi hoàn thành, tăng biến đếm
            if dem >= sltt:
                with lock:
                    print(f'{GREEN}DONE {dem}{RED}/{GREEN}{sltt} Account TikTok')  # In kết quả khi đạt đủ số lượng
                driver.close()
                return
            else:
                with lock:
                    print(f'{RESET}Luồng {thread_id+1} {GREEN}Đã Tạo Tài Khoản Thành Công: {YELLOW}{dem}{RED}/{GREEN}{sltt}')  # Thông báo tạm thời
                driver.close()
                print(f'{RESET}Luồng {thread_id+1} {BLUE}Wait 60 seconds to continue...')
                sleep(60)
        except Exception as e:
            with lock:
                print(f'{RESET}Luồng {thread_id+1} {RED}ACCOUNT CREATION FAILED !\n{e}')
            driver.close()
            sleep(10)

def run_multiple_threads(num_threads, sltt):
    threads = []
    for i in range(num_threads):
        thread = threading.Thread(target=START_TIKTOK, args=(i, sltt))
        threads.append(thread)
        thread.start()
        sleep(10)
    for thread in threads:
        thread.join()  # Đợi tất cả các luồng kết thúc

banner()
sltt = int(input(f'{GREEN}Nhập Số Lượng Tài Khoản TikTok Muốn Reg: {YELLOW}'))
soluong = int(input(f'{GREEN}Nhập Số Luồng: {YELLOW}'))

if __name__ == "__main__":
    run_multiple_threads(soluong, sltt)