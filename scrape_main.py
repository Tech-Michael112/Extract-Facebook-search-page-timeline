import requests
import json
import time
import csv
from datetime import datetime
import os
import html
import re
import sys
from openai import OpenAI
import random
import uuid
import signal
import threading
from queue import Queue
from tqdm import tqdm

"""
THIS SCRIPT IS WRITTEN BY MICHAEL FOR SCRAPING FACEBOOK ENGAGEMENT POSTS TIMELINES AND OTHERS
"""

#----------( color
green = '\033[32m'
red = '\033[91m'
blue = '\033[96m'
default = '\033[0m'

os.system('clear')

def clear():
    os.system('clear')
token = None
client = None
api_key = "sk-proj-jdLnxy_Yaw8oGwl95TwVAX_2oZoUHK9n6iZurWn7WHojhQFWZvrXveogf12A" + "AF4T4EiKqd3yAjT3B" + "lbkFJe4o_mHXzp64haXJjZXfsHN2VWOp_3iNVohqyyW33resDDCoph26HHHAZaJNsuBHb" + "6N7-jXl88A"
TOKEN_FILE = "saved_token.json"
all_timeline_posts = []
timeline_posts_lock = threading.Lock()
active_timeline_threads = 0
max_timeline_threads = 10
timeline_queue = Queue()
timeline_stop_event = threading.Event()
def load_saved_token():
    try:
        if os.path.exists(TOKEN_FILE):
            with open(TOKEN_FILE, 'r') as f:
                data = json.load(f)
                return data.get('token'), data.get('username')
    except:
        pass
    return None, None

def save_token(token, username):
    try:
        with open(TOKEN_FILE, 'w') as f:
            json.dump({'token': token, 'username': username}, f)
    except:
        pass

def delete_saved_token():
    try:
        if os.path.exists(TOKEN_FILE):
            os.remove(TOKEN_FILE)
    except:
        pass

def check_token_with_username():
    global token
    if not token:
        return False, None
    
    try:
        url = "https://graph.facebook.com/me"
        params = {"access_token": token, "fields": "name,id"}
        response = requests.get(url, params=params, timeout=10)
        if response.status_code == 200:
            user_data = response.json()
            return True, user_data.get('name')
        return False, None
    except:
        return False, None

def auto_login():
    global token
    saved_token, saved_username = load_saved_token()
    
    if saved_token:
        token = saved_token
        is_valid, username = check_token_with_username()
        if is_valid:
            print(f"-login successful! Welcome back, {username}")
            time.sleep(1)
            return True
        else:
            print(" Saved token expired. Please login again.")
            delete_saved_token()
            token = None
    return False

def show_login_menu():
    global token
    if auto_login():
        main_menu()
        return
        
    while True:
        clear()
        print("-"*50)
        print(" SCRAPER LOGIN")
        print("-"*50)
        print("1. Email & Password Login")
        print("2. Cookie Login") 
        print("3. Token Login")
        print("4. Exit")
        print("-"*50)
        
        choice = input("Choose login method (1-4): ").strip()
        
        if choice == "1":
            email_login()
        elif choice == "2":
            cookie_login()
        elif choice == "3":
            token_login()
        elif choice == "4":
            print("Goodbye!")
            exit()
        else:
            print("Invalid choice. Please try again.")

def get_random_carrier():
    carriers = ["CHINA UNICOM", "CHINA MOBILE", "CHINA TELECOM", "VERIZON", "AT&T", "T-MOBILE", "VODAFONE"]
    return random.choice(carriers)

def email_login():
    print("\n" + "-"*30)
    print("EMAIL & PASSWORD LOGIN")
    print("-"*30)
    
    email = input("Enter email/phone/username: ").strip()
    password = input("Enter password: ").strip()
    
    if not email or not password:
        print("Email and password cannot be empty.")
        input("Press Enter to continue...")
        return
    
    print("Logging in...")
    success, token_result, username = attempt_email_login(email, password)
    
    if success:
        global token
        token = token_result
        print(f"{green} Login successful! Welcome,{blue}-- {username}{default}")
        save_token(token, username)
        time.sleep(1)
        main_menu()
    else:
        print(" Login failed. Please check your credentials.")
        input("Press Enter to continue...")



import UUID4 



def attempt_email_login(email, password):
    
    try:
        session = requests.Session()
        uaa = (f"[FBAN/FB4A;FBAV/{random.randint(517,999)}.0.0.{random.randint(33,99)}.{random.randint(65,929)};"
              f"FBBV/{random.randint(480086166,999999999999)};FBDM/{{density=2.0,width=720,height=1504}};"
              f"FBLC/en_GB;FBRV/{random.randint(480086166,999999999999)};FBCR/{get_random_carrier()};FBMF/LGE;FBBD/google;"
              f"FBPN/com.facebook.katana;FBDV/Nexus 9;FBSV/9;FBOP/1;FBCA/arm64-v8a:;]")

        pwd_string = f"#PWD_FB4A:0:{str(int(time.time()))}:{password}"

        variables_data = {
            "params": {
                "params": json.dumps({
                    "params": json.dumps({
                        "client_input_params": {
                            "sim_phones": [],
                            "aymh_accounts": [{
                                "profiles": {
                                    "id": {
                                        "is_derived": 0,
                                        "credentials": [],
                                        "account_center_id": "",
                                        "profile_picture_url": "",
                                        "small_profile_picture_url": None,
                                        "notification_count": 0,
                                        "token": "",
                                        "last_access_time": 0,
                                        "has_smartlock": 0,
                                        "credential_type": "none",
                                        "password": "",
                                        "from_accurate_privacy_result": 0,
                                        "dbln_validated": 0,
                                        "user_id": "",
                                        "name": "",
                                        "nta_eligibility_reason": None,
                                        "username": "",
                                        "account_source": ""
                                    }
                                },
                                "id": ""
                            }],
                            "secure_family_device_id": str(uuid.uuid4()),
                            "attestation_result": {
                                "errorMessage": "KeyAttestationException: No key found!"
                            },
                            "has_granted_read_contacts_permissions": 0,
                            "auth_secure_device_id": "",
                            "has_whatsapp_installed": 0,
                            "password": pwd_string,
                            "sso_token_map_json_string": "",
                            "block_store_machine_id": "",
                            "cloud_trust_token": None,
                            "event_flow": "login_manual",
                            "password_contains_non_ascii": "false",
                            "sim_serials": [],
                            "client_known_key_hash": "",
                            "encrypted_msisdn": "",
                            "has_granted_read_phone_permissions": 0,
                            "app_manager_id": "",
                            "should_show_nested_nta_from_aymh": 0,
                            "device_id": str(uuid.uuid4()),
                            "zero_balance_state": "",
                            "login_attempt_count": 1,
                            "machine_id": "",
                            "flash_call_permission_status": {
                                "READ_PHONE_STATE": "DENIED",
                                "READ_CALL_LOG": "DENIED",
                                "ANSWER_PHONE_CALLS": "DENIED"
                            },
                            "accounts_list": [],
                            "family_device_id": str(uuid.uuid4()),
                            "fb_ig_device_id": [],
                            "device_emails": [],
                            "try_num": 2,
                            "lois_settings": {
                                "lois_token": ""
                            },
                            "event_step": "home_page",
                            "headers_infra_flow_id": "",
                            "openid_tokens": {},
                            "contact_point": email,
                        },
                        "server_params": {
                            "should_trigger_override_login_2fa_action": 0,
                            "is_vanilla_password_page_empty_password": 0,
                            "is_from_logged_out": 0,
                            "should_trigger_override_login_success_action": 0,
                            "login_credential_type": "none",
                            "server_login_source": "login",
                            "waterfall_id": str(uuid.uuid4()),
                            "two_step_login_type": "one_step_login",
                            "login_source": "Login",
                            "is_platform_login": 0,
                            "pw_encryption_try_count": 1,
                            "INTERNAL__latency_qpl_marker_id": 36707139,
                            "is_from_aymh": 0,
                            "offline_experiment_group": "caa_iteration_v6_perf_fb_2",
                            "is_from_landing_page": 0,
                            "password_text_input_id": "ediayq:62",
                            "is_from_empty_password": 0,
                            "is_from_msplit_fallback": 0,
                            "ar_event_source": "login_home_page",
                            "username_text_input_id": "ediayq:61",
                            "layered_homepage_experiment_group": None,
                            "device_id": str(uuid.uuid4()),
                            "INTERNAL__latency_qpl_instance_id": 8.692154900056E13,
                            "reg_flow_source": "lid_landing_screen",
                            "is_caa_perf_enabled": 1,
                            "credential_type": "password",
                            "is_from_password_entry_page": 0,
                            "caller": "gslr",
                            "family_device_id": str(uuid.uuid4()),
                            "is_from_assistive_id": 0,
                            "access_flow_version": "pre_mt_behavior",
                            "is_from_logged_in_switcher": 0
                        }
                    })
                }),
                "bloks_versioning_id": "3711cb070fe0ab5acd59ae663b1ae4dc75db6f0c463d26a232fd9d72a63fb3e5",
                "app_id": "com.bloks.www.bloks.caa.login.async.send_login_request"
            },
            "scale": "2",
            "nt_context": {
                "using_white_navbar": True,
                "styles_id": "cfe75e13b386d5c54b1de2dcca1bee5a",
                "pixel_ratio": 2,
                "is_push_on": True,
                "debug_tooling_metadata_token": None,
                "is_flipper_enabled": False,
                "theme_params": [],
                "bloks_version": "3711cb070fe0ab5acd59ae663b1ae4dc75db6f0c463d26a232fd9d72a63fb3e5"
            }
        }

        payload = {
            'method': "post",
            'pretty': "false",
            'format': "json",
            'server_timestamps': "true",
            'locale': "en_GB",
            'purpose': "fetch",
            'fb_api_req_friendly_name': "FbBloksActionRootQuery-com.bloks.www.bloks.caa.login.async.send_login_request",
            'fb_api_caller_class': "graphservice",
            'client_doc_id': "119940804214876861379510865434",
            'variables': json.dumps(variables_data),
            'fb_api_analytics_tags': json.dumps(["GraphServices"]),
            'client_trace_id': str(uuid.uuid4()),
        }
        
        headers = {
            'User-Agent': uaa,
            'x-fb-connection-type': "WIFI.ETHERNET",
            'x-tigon-is-retry': "False",
            'x-fb-device-group': "257",
            'x-graphql-request-purpose': "fetch",
            'x-fb-privacy-context': "3643298472347298",
            'x-fb-friendly-name': "FbBloksActionRootQuery-com.bloks.www.bloks.caa.login.async.send_login_request",
            'x-graphql-client-library': "graphservice",
            'x-fb-net-hni': str(random.randint(46001, 99999)),
            'x-fb-sim-hni': str(random.randint(46001, 99999)),
            'authorization': "OAuth 350685531728|62f8ce9f74b12f84c123cc23437a4a32",
            'x-fb-request-analytics-tags': json.dumps({
                "network_tags": {
                    "product": "350685531728",
                    "purpose": "fetch",
                    "request_category": "graphql",
                    "retry_attempt": "0"
                },
                "application_tags": "graphservice"
            }),
            'x-fb-http-engine': "Tigon/Liger",
            'x-fb-client-ip': "True",
            'x-fb-server-cluster': "True"
        }

        url = "https://graph.facebook.com/graphql"
        response = session.post(url, headers=headers, data=payload, timeout=30)
        response_data = response.json()
        response_str = json.dumps(response_data)

        if 'access_token' in response_str:
            access_token_match = re.search(r'"access_token":"([^"]+)"', response_str)
            if access_token_match:
                token = access_token_match.group(1)
                is_valid, username = check_token_with_username(token)
                if is_valid:
                    return True, token, username
                
                return True, token, "User"
        
        elif 'com.bloks.www.ap.two_step_verification.entrypoint_async' in response_str:
            print(" Two-factor authentication required. CP. Please use token login instead.")
            return False, None, None
            
        
        elif 'incorrect_password' in response_str.lower() or 'invalid_credentials' in response_str.lower():
            print(" Incorrect password or username.")
            return False, None, None
            
    except requests.exceptions.ConnectionError:
        print(" Connection error. Please check your internet connection.")
    except requests.exceptions.Timeout:
        print(" Request timeout. Please try again.")
    except Exception as e:
        print(f" Login error: {e}")
    
    return False, None, None





def cookie_login():
    global token
    print("\n" + "-"*30)
    print("COOKIE LOGIN")
    print("-"*30)
    print(" Enter your Facebook cookies: e.g (datr, c_user, sb, fr) ")
    
    cookies = input("Cookies?: ").strip()
    
    if not cookies:
        print("Error: No cookies provided!")
        input("Press Enter to continue...")
        return
    url = "https://diluteprog.pythonanywhere.com/extract_facebook_app_token"
    payload = {
        "cookies": cookies
    }
    headers = {
        'User-Agent': "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/116.0.0.0 Safari/537.36",
        'Accept-Encoding': "gzip, deflate, br, zstd",
        'Content-Type': "application/json",
        'sec-ch-ua-platform': "\"Android\"",
        'sec-ch-ua': "\"Chromium\";v=\"140\", \"Not=A?Brand\";v=\"24\", \"Android WebView\";v=\"140\"",
        'sec-ch-ua-mobile': "?1",
        'Origin': "https://diluteprog.pythonanywhere.com",
        'X-Requested-With': "mark.via.gp",
        'Sec-Fetch-Site': "same-origin",
        'Sec-Fetch-Mode': "cors",
        'Sec-Fetch-Dest': "empty",
        'Referer': "https://diluteprog.pythonanywhere.com/",
        'Accept-Language': "en-GB,en-US;q=0.9,en;q=0.8"
    }
    
    try:
        print("Extracting token from cookies...")
        response = requests.post(
            url, 
            data=json.dumps(payload), 
            headers=headers,
            timeout=30
        )
        if response.status_code == 200:
            data = response.json()     
            if "token" in data:
                token = data["token"]
                print(f" Token extracted successfully!")
                print('\033[1;96m '+token+'\033[0m')
                
                
                is_valid, username = check_token_with_username()
                
                if is_valid:
                    print(f" Token is valid! Welcome, {username}")
                    save_token(token, username)
                    time.sleep(1)
                    main_menu()
                else:
                    print(" Extracted token is invalid. Please try again.")
                    token = None
                    input("Press Enter to continue...")
            else:
                print(f" Error: No token found in response")
                print(f"Response: {data}")
                token = None
                input("Press Enter to continue...")
        else:
            print(f" Error: {response.status_code}")
            print(f"Response: {response.text}")
            token = None
            input("Press Enter to continue...")
            
    except requests.exceptions.RequestException as e:
        print(f" Network error: {e}")
        token = None
        input("Press Enter to continue...")
    except json.JSONDecodeError as e:
        print(f" Invalid JSON response: {e}")
        token = None
        input("Press Enter to continue...")
    except Exception as e:
        print(f" Unexpected error: {e}")
        token = None
        input("Press Enter to continue...")
        
        
        
        
        
        
def token_login():
    global token
    print("\n" + "-"*30)
    print("TOKEN LOGIN")
    print("-"*30)
    token = input("Enter your Facebook token: ").strip()
    
    is_valid, username = check_token_with_username()
    
    if is_valid:
        print(f" Token is valid! Welcome, {username}")
        save_token(token, username)
        time.sleep(1)
        main_menu()
    else:
        print(" Invalid token. Please try again.")
        token = None
        input("Press Enter to continue...")

def check_token():
    global token
    if not token:
        return False
    
    try:
        url = "https://graph.facebook.com/me"
        params = {"access_token": token}
        response = requests.get(url, params=params, timeout=10)
        return response.status_code == 200
    except:
        return False

def main_menu():
    global token
    while True:
        clear()
   
        is_valid, username = check_token_with_username()
        if is_valid and username:
            print(f"\n User: {green}{username}{default}")
        
        print("-"*50)
        print("MAIN")
        print("-"*50)
        print("1. Scrape with Text Search")
        print("2. Scrape with AI Model") 
        print("3. Check Token Status")
        print("4. Logout")
        print("-"*50)
        
        choice = input("Choose option (1-4): ").strip()
        
        if choice == "1":
            text_search_scrape()
        elif choice == "2":
            ai_search_scrape()
        elif choice == "3":
            check_token_status()
        elif choice == "4":
            token = None
            delete_saved_token()
            print(" Logged out successfully.")
            break
        else:
            print("Invalid choice. Please try again.")

def check_token_status():
    is_valid, username = check_token_with_username()
    if is_valid:
        print(f" Token is valid and active")
        print(f" Username: {username}")
    else:
        print(" Token is invalid or expired")
    input("Press Enter to continue...")

def text_search_scrape():
    print("\n" + "-"*30)
    print("TEXT SEARCH")
    print("-"*30)
    search_term = input("Enter search term: ").strip()
    
    if not search_term:
        print("Search term cannot be empty.")
        return
    
    print(f"Starting scrape for: {search_term}")
    extract_all_pages(search_term, max_pages=5556)

def ai_search_scrape():
    global client
    print("\n" + "-"*30)
    print("AI SEARCH SCRAPING")
    print("-"*30)
    
    try:
        client = OpenAI(api_key=api_key)
    except:
        print("Failed to initialize AI client. Check API key.")
        return
    
    search_term = input("Enter base search term: ").strip()
    
    if not search_term:
        print("Search term cannot be empty.")
        return
    
    suggestions = generate_search_suggestions(search_term)
    
    if not suggestions:
        print("No suggestions generated. Using original term.")
        suggestions = [search_term]
    
    print(f"\nGenerated {len(suggestions)} search terms:")
    for i, term in enumerate(suggestions, 1):
        print(f"{i}. {term}")
    
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    combined_filename = f'ai_scraping_combined_{timestamp}.csv'
    
    print(f"\nAll results will be saved to: {combined_filename}")
    print(f"Starting scrape for {len(suggestions)} search terms...")
    
    all_ai_posts = []
    all_user_ids = set()
    for i, term in enumerate(suggestions, 1):
        print(f"\n[{i}/{len(suggestions)}] Scraping: {term}")
        term_posts, term_user_ids = extract_all_pages(term, save_individual=False)
 
        for post in term_posts:
            post['search_term_used'] = term
        
        all_ai_posts.extend(term_posts)
        all_user_ids.update(term_user_ids)
        print(f"Collected {len(term_posts)} posts and {len(term_user_ids)} user IDs for '{term}'")
        
    if all_ai_posts:
        save_all_posts_to_csv(all_ai_posts, combined_filename)
        print(f"\nTotal AI scraping complete!")
        print(f"Saved {green}{len(all_ai_posts)} {default}posts to {combined_filename}")
        
        if all_user_ids:
            print(f"\nFound {len(all_user_ids)} unique user IDs for timeline scraping")
            scrape_timelines_from_user_ids(list(all_user_ids))
        
    else:
        print("No posts collected from AI scraping.")
        print(53*"-")

def save_all_posts_to_csv(posts_data, filename):
    if not posts_data:
        return
    
    fieldnames = [
        'search_term_used', 'unique_id', 'logging_id', 'data_diff_item_id', 'data_diff_content_id',
        'edge_index', 'bundle_index', 'attribute_index', 'user_id', 'user_name', 
        'user_short_name', 'user_url', 'user_profile_picture', 'user_is_verified', 
        'user_friendship_status', 'user_subscribe_status', 'user_gender', 
        'user_is_page_or_profile_plus_actor', 'post_id', 'legacy_post_id', 
        'cache_id', 'creation_time', 'readable_creation_time', 'publish_time', 
        'readable_publish_time', 'message', 'privacy_label', 'privacy_type', 
        'viewer_save_state', 'story_save_type', 'like_count', 'reaction_count', 
        'comment_count', 'share_count', 'post_type', 'is_reel', 'story_url', 
        'url', 'collaborator_count', 'story_location', 'content_owner_id', 
        'page_id', 'video_id'
    ]
    
    try:
        with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writeheader()
            for post in posts_data:
                row = {field: post.get(field, '') for field in fieldnames}
                writer.writerow(row)
        
        print(f"Saved {len(posts_data)} posts to {filename}")
        
    except Exception as e:
        print(f"Save error: {e}")

def generate_search_suggestions(search_term, n_suggestions=2):
    global client
    try:
        prompt = (
            f"Generate {n_suggestions} realistic Facebook search suggestions for '{search_term}'. "
            "Make them concise, varied, and plausible as Facebook search autocomplete suggestions. "
            "Return only the search terms, one per line, no numbering."
        )
        
        response = client.responses.create(
            model="gpt-4o-mini",
            input=prompt,
            temperature=0.7
        )
        
        text_output = response.output[0].content[0].text
        suggestions = [
            line.strip().lstrip("0123456789.- ") 
            for line in text_output.replace(",", "\n").split("\n") 
            if line.strip()
        ][:n_suggestions]
        
        return suggestions
        
    except Exception as e:
        print(f"AI generation failed: {e}")
        return []

def fetch_page(search_query, cursor=None):
    global token
    if not token:
        return None
    
    url = "https://graph-fallback.facebook.com/graphql"

    variables = {
        "supported_experiences": [
            "ADS_PARALLEL_FETCH", "DENSE_RESULT_PAGE", "FAST_FILTERS", "FILTERS", 
            "FILTERS_AS_SEE_MORE", "INSTANT_FILTERS", "MARKETPLACE_ON_GLOBAL", 
            "MIXED_MEDIA", "NATIVE_TEMPLATES", "NT_SPLIT_VIEWS", "PHOTO_STREAM_VIEWER", 
            "SEARCH_INTERCEPT", "SEARCH_SNIPPETS_ICONS_ENABLED", "SEE_MORE_ON_TABS", 
            "SUPPORTS_GRID", "USAGE_COLOR_SERP", "commerce_groups_search", "keyword_only"
        ],
        "entered_query_text": search_query,
        "image_large_aspect_width": 720,
        "enable_bloks": True,
        "image_large_aspect_height": 376,
        "bsid": "422df552-f09d-4609-a0a1-e42e2829ac50",
        "bloks_version": "3711cb070fe0ab5acd59ae663b1ae4dc75db6f0c463d26a232fd9d72a63fb3e5",
        "profile_image_size": 188,
        "enable_at_stream": True,
        "search_query_arguments": {
            "family_device_id": str(uuid.uuid4()),
        },
        "image_low_width": 240,
        "tsid": "9b80ca8b-bd2f-443a-92b0-79a94ef565bb",
        "image_medium_width": 360,
        "independent_module_or_first_unit": True,
        "product_item_image_size": 304,
        "ui_theme_name": "APOLLO_FULL_BLEED",
        "scale": "2",
        "bqf": f"keywords_search({search_query})",
        "inline_comments_location": "search",
        "nt_context": {
            "using_white_navbar": True,
            "styles_id": "cfe75e13b386d5c54b1de2dcca1bee5a",
            "pixel_ratio": 2,
            "is_push_on": True,
            "debug_tooling_metadata_token": None,
            "is_flipper_enabled": False,
            "theme_params": [],
            "bloks_version": "3711cb070fe0ab5acd59ae663b1ae4dc75db6f0c463d26a232fd9d72a63fb3e5"
        },
        "should_fetch_dubbed_mapping_track": True,
        "image_high_width": 720,
        "should_fetch_fallback_actions": True,
        "should_fetch_auto_dubbing_in_progress": True,
        "fetch_streaming_actions": True,
        "request_index": 0,
        "use_native_entrypoint_for_stars_on_reels": True,
        "filters_enabled": False,
        "should_fetch_collaborators_from_story": True
    }
    
    if cursor:
        variables["end_cursor"] = cursor

    payload = {
        'method': "post",
        'pretty': "false",
        'format': "json",
        'server_timestamps': "true",
        'locale': "en-us",
        'fb_api_req_friendly_name': "SearchResultsGraphQL-pagination_query",
        'fb_api_caller_class': "graphservice",
        'client_doc_id': "39590791072892803830010351713",
        'variables': json.dumps(variables),
        'fb_api_analytics_tags': "[\"pagination_query\",\"GraphServices\"]",
        'client_trace_id': "7b1c4c2a-c7b5-4fbb-a124-59cb18495d0d"
    }
    headers = {
        'User-Agent': "[FBAN/FB4A;FBAV/486.0.0.66.70;FBBV/653066364;FBDM/{density=2.0,width=720,height=1504};FBLC/en_GB;FBRV/656162831;FBCR/CHINA UNICOM;FBMF/Xiaomi;FBBD/Redmi;FBPN/com.facebook.mahos;FBDV/23106RN0DA;FBSV/9;FBOP/1;FBCA/arm64-v8a:;]",
        'x-fb-qpl-active-flows-json': "{\"schema_version\":\"v2\",\"inprogress_qpls\":[{\"marker_id\":25952257,\"annotations\":{\"current_endpoint\":\"SearchResultsFragment:graph_search_results_page_blended\"}}],\"snapshot_attributes\":{}}",
        'x-fb-rmd': "state=URL_MODIFIED;v=1;ip=105.112.31.104;tkn=fc838385a7da03e146c44a3569bcbe2e;reqTime=2205;recvTime=2205;rn=TIMER_EXPIRED;if=Wifi;fbn=2;fbu=1;fbr=2",
        'x-fb-congestion-signal': "0",
        'x-fb-device-group': "419",
        'x-tigon-is-retry': "False",
        'x-fb-connection-type': "WIFI.ETHERNET",
        'x-zero-eh': "2,a89d5c8639e0618c27598e3394093faa,AUD3Ln-tEjuC0DTGZg3z88nf9JO4En0jMuVSS4EYMuEkroNtenNWy-7jgRR95VhkTDw",
        'x-fb-friendly-name': "SearchResultsGraphQL-pagination_query",
        'x-graphql-client-library': "graphservice",
        'x-fb-session-id': "nid=/9a6ND+N2yUQ;tid=975;nc=0;fc=0;bc=0;cid=7cf720dc6335c5ebd05d61996db03eca",
        'priority': "u=3, i",
        'x-fb-background-state': "1",
        'x-fb-net-hni': str(random.randint(46001,99999)),
        'x-fb-sim-hni': str(random.randint(46001,99999)),
        'authorization': f"OAuth {token}",
        'x-fb-request-analytics-tags': "{\"network_tags\":{\"product\":\"350685531728\",\"purpose\":\"none\",\"request_category\":\"graphql\",\"retry_attempt\":\"0\"},\"application_tags\":\"graphservice\"}",
        'x-fb-http-engine': "Tigon/Liger",
        'x-fb-client-ip': "True",
        'x-fb-server-cluster': "True",
        'x-fb-conn-uuid-client': "7cf720dc6335c5ebd05d61996db03eca"
    }
    try:
        response = requests.post(url, data=payload, headers=headers, timeout=30)
        print(f"Status: {response.status_code}")
        lines = response.text.strip().split('\n')
        parsed_data = {}
        pagination_data = {}        
        for line in lines:
            if line.strip():  
                try:
                    data_part = json.loads(line)
                    if 'data' in data_part and 'search_query' in data_part['data']:
                        parsed_data = data_part
                    if 'data' in data_part and 'page_info' in data_part.get('data', {}):
                        pagination_data = data_part
                except json.JSONDecodeError:
                    continue      
        if parsed_data and pagination_data:
            if 'data' in pagination_data and 'page_info' in pagination_data['data']:
                if 'search_query' in parsed_data['data'] and 'combined_results' in parsed_data['data']['search_query']:
                    parsed_data['data']['search_query']['combined_results']['page_info'] = pagination_data['data']['page_info']        
        return parsed_data if parsed_data else None                
    except requests.exceptions.RequestException:
        return None
    except Exception:
        return None





def clean_text(text):
    if not text:
        return ""
    text = html.unescape(text)
    text = re.sub(r'[^\w\s.,!?;:()\-]', '', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text

def extract_user_info(actor):
    if not actor:
        return {}
    
    return {
        'user_id': actor.get('id'),
        'user_name': actor.get('name'),
        'user_short_name': actor.get('short_name'),
        'user_url': actor.get('url'),
        'user_profile_picture': actor.get('profile_picture', {}).get('uri') if actor.get('profile_picture') else None,
        'user_is_verified': actor.get('is_verified'),
        'user_friendship_status': actor.get('friendship_status'),
        'user_subscribe_status': actor.get('subscribe_status'),
        'user_gender': actor.get('gender'),
        'user_is_page_or_profile_plus_actor': actor.get('is_page_or_profile_plus_actor')
    }
def extract_post_metadata(post):
    if not post:
        return {}    
    post_id = post.get('id')
    legacy_post_id = post.get('legacy_api_story_id')
    cache_id = post.get('cache_id')   
    creation_time = post.get('creation_time')
    readable_creation_time = None
    if creation_time:
        try:
            readable_creation_time = datetime.fromtimestamp(creation_time).strftime('%Y-%m-%d %H:%M:%S')
        except:
            readable_creation_time = "Invalid"
    tracking = post.get('tracking')
    publish_time = None
    if tracking:
        try:
            tracking_data = json.loads(tracking)
            page_insights = tracking_data.get('page_insights', {})
            if page_insights:
                first_insight = next(iter(page_insights.values()))
                publish_time = first_insight.get('post_context', {}).get('publish_time')
        except:
            publish_time = None
    readable_publish_time = None
    if publish_time:
        try:
            readable_publish_time = datetime.fromtimestamp(publish_time).strftime('%Y-%m-%d %H:%M:%S')
        except:
            readable_publish_time = "Invalid"
    message_text = clean_text(post.get('message', {}).get('text', '')) 
    privacy_label = post.get('privacy_label')
    privacy_type = post.get('privacy_scope', {}).get('type') if post.get('privacy_scope') else None    
    save_info = post.get('save_info', {})
    viewer_save_state = save_info.get('viewer_save_state')
    story_save_type = save_info.get('story_save_type')   
    feedback = post.get('feedback', {})
    like_count = feedback.get('likers', {}).get('count')
    reaction_count = feedback.get('reactors', {}).get('count')
    comment_count = feedback.get('top_level_comments', {}).get('total_count')
    share_count = feedback.get('reshares', {}).get('count')   
    attachments = post.get('attachments', [])
    post_type = "Standard"
    is_reel = False
    story_url = None  
    for attachment in attachments:
        style_infos = attachment.get('style_infos', [])
        for style_info in style_infos:
            if style_info.get('__typename') == 'FBShortsShareAttachmentStyleInfo':
                is_reel = True
                post_type = "Reel"
                fb_shorts_story = style_info.get('fb_shorts_story', {})
                story_url = fb_shorts_story.get('storyUrl')
                break    
    return {
        'post_id': post_id,
        'legacy_post_id': legacy_post_id,
        'cache_id': cache_id,
        'creation_time': creation_time,
        'readable_creation_time': readable_creation_time,
        'publish_time': publish_time,
        'readable_publish_time': readable_publish_time,
        'message': message_text,
        'privacy_label': privacy_label,
        'privacy_type': privacy_type,
        'viewer_save_state': viewer_save_state,
        'story_save_type': story_save_type,
        'like_count': like_count,
        'reaction_count': reaction_count,
        'comment_count': comment_count,
        'share_count': share_count,
        'post_type': post_type,
        'is_reel': is_reel,
        'story_url': story_url,
        'url': post.get('url')
    }
def extract_post_data(data):
    posts_data = []
    user_ids = set() 
    try:
        if not data or 'data' not in data or 'search_query' not in data['data']:
            return [], user_ids            
        search_data = data['data']['search_query']
        if 'combined_results' not in search_data:
            return [], user_ids            
        edges = search_data.get('combined_results', {}).get('edges', [])        
        print(f"Found {len(edges)} edges")        
        for i, edge in enumerate(edges):
            if not edge:
                continue                
            unique_id = edge.get('unique_id')
            logging_id = edge.get('logging_id')
            data_diff_item_id = edge.get('data_diff_item_id')
            data_diff_content_id = edge.get('data_diff_content_id')            
            native_template_view = edge.get('native_template_view', {})
            if not native_template_view:
                continue    
            native_template_bundles = native_template_view.get('native_template_bundles', [])            
            if native_template_bundles:
                for bundle_idx, bundle in enumerate(native_template_bundles):
                    if not bundle:
                        continue                        
                    nt_bundle_attrs = bundle.get('nt_bundle_attributes', [])                    
                    for attr_idx, attr in enumerate(nt_bundle_attrs):
                        if not attr:
                            continue                            
                        if attr.get('__typename') == 'NTStoryAttribute':
                            post = attr.get('story_value', {})
                            if post:
                                actors = post.get('actors', [])
                                primary_actor = actors[0] if actors else {}
                                user_info = extract_user_info(primary_actor)                                                          
                                user_id = primary_actor.get('id')
                                if user_id:
                                    user_ids.add(user_id)                              
                                post_metadata = extract_post_metadata(post)                               
                                collaborators = post.get('collaborators', [])
                                collaborator_count = len(collaborators)                               
                                tracking_data = {}
                                tracking_raw = post.get('tracking')
                                if tracking_raw:
                                    try:
                                        tracking_data = json.loads(tracking_raw)
                                    except:
                                        tracking_data = {}                                
                                comprehensive_data = {
                                    'unique_id': unique_id,
                                    'logging_id': logging_id,
                                    'data_diff_item_id': data_diff_item_id,
                                    'data_diff_content_id': data_diff_content_id,
                                    'edge_index': i,
                                    'bundle_index': bundle_idx,
                                    'attribute_index': attr_idx,
                                    **user_info,
                                    **post_metadata,
                                    'collaborator_count': collaborator_count,
                                    'story_location': tracking_data.get('story_location'),
                                    'content_owner_id': tracking_data.get('content_owner_id_new'),
                                    'page_id': tracking_data.get('page_id'),
                                    'video_id': tracking_data.get('video_id')
                                }                               
                                posts_data.append(comprehensive_data)       
        return posts_data, user_ids        
    except Exception as e:
        print(f"\033[91m Error extracting post data: {e}\033[0m")
        return [], set()

def save_to_csv(posts_data, filename='facebook_posts.csv'):
    if not posts_data:
        return  
    fieldnames = [
        'unique_id', 'logging_id', 'data_diff_item_id', 'data_diff_content_id',
        'edge_index', 'bundle_index', 'attribute_index', 'user_id', 'user_name', 
        'user_short_name', 'user_url', 'user_profile_picture', 'user_is_verified', 
        'user_friendship_status', 'user_subscribe_status', 'user_gender', 
        'user_is_page_or_profile_plus_actor', 'post_id', 'legacy_post_id', 
        'cache_id', 'creation_time', 'readable_creation_time', 'publish_time', 
        'readable_publish_time', 'message', 'privacy_label', 'privacy_type', 
        'viewer_save_state', 'story_save_type', 'like_count', 'reaction_count', 
        'comment_count', 'share_count', 'post_type', 'is_reel', 'story_url', 
        'url', 'collaborator_count', 'story_location', 'content_owner_id', 
        'page_id', 'video_id'
    ]    
    try:
        file_exists = os.path.isfile(filename)     
        with open(filename, 'a', newline='', encoding='utf-8') as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)        
            if not file_exists:
                writer.writeheader()          
            for post in posts_data:
                row = {field: post.get(field, '') for field in fieldnames}
                writer.writerow(row)    
        print(f"Saved {green}{len(posts_data)}{default} posts")        
    except Exception as e:
        print(f"Save error: {e}")

def load_existing_cursors(cursor_file='cursors.json'):
    try:
        if os.path.exists(cursor_file):
            with open(cursor_file, 'r') as f:
                return set(json.load(f))
        return set()
    except:
        return set()

def save_cursor(cursor, cursor_file='cursors.json'):
    try:
        existing_cursors = load_existing_cursors(cursor_file)
        existing_cursors.add(cursor)
        with open(cursor_file, 'w') as f:
            json.dump(list(existing_cursors), f)
    except Exception:
        pass

def get_pagination_info(data):
    try:
        if 'data' in data and 'search_query' in data['data']:
            search_data = data['data']['search_query']            
            if 'combined_results' in search_data and 'page_info' in search_data['combined_results']:
                page_info = search_data['combined_results']['page_info']
                return page_info.get('has_next_page', False), page_info.get('end_cursor')            
            if 'page_info' in search_data:
                page_info = search_data['page_info']
                return page_info.get('has_next_page', False), page_info.get('end_cursor')                
    except Exception:
        pass     
    return False, None

def extract_all_pages(search_query, max_pages=1100, save_individual=True):
    all_posts = []
    all_user_ids = set()  
    cursor = None
    page_count = 0
    empty_pages = 0
    max_empty = 10    
    used_cursors = load_existing_cursors()   
    print(f"Starting complete extraction for: '{search_query}'")    
    while page_count < max_pages and empty_pages < max_empty:
        page_count += 1        
        data = fetch_page(search_query, cursor)       
        if not data:
            print(f"Page {page_count}: Failed to fetch data")
            empty_pages += 1
            continue
        if 'data' not in data or 'search_query' not in data['data']:
            print(f"Page {page_count}: Invalid data structure in response")
            empty_pages += 1
            continue        
        page_posts, user_ids = extract_post_data(data)
        all_user_ids.update(user_ids)       
        if page_posts:
            all_posts.extend(page_posts)
            empty_pages = 0 
            print(f"Page {page_count}: Extracted {len(page_posts)} posts (Total: {len(all_posts)}) | User IDs: {len(user_ids)}")
        else:
            empty_pages += 1
            print(f"Page {page_count}: No posts found (Empty pages: {empty_pages})")     
        has_next_page, next_cursor = get_pagination_info(data)        
        if has_next_page and next_cursor:
            if next_cursor in used_cursors:
                print("Reached duplicate cursor - stopping extraction")
                break            
            cursor = next_cursor
            save_cursor(cursor)
            print(f"Next page available...")
        else:
            print('\n\n');print(53*"-"); print(f"{blue} No more pages available - extraction complete{default}")
            break        
        time.sleep(0)   
    print(f"Extraction complete for '{search_query}': {len(all_posts)} total posts, {len(all_user_ids)} user IDs")    
    if all_posts and save_individual:
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        final_filename = f'facebook_posts_{search_query.replace(" ", "_")}_FINAL_{timestamp}.csv'      
        fieldnames = [
            'unique_id', 'logging_id', 'data_diff_item_id', 'data_diff_content_id',
            'edge_index', 'bundle_index', 'attribute_index', 'user_id', 'user_name', 
            'user_short_name', 'user_url', 'user_profile_picture', 'user_is_verified', 
            'user_friendship_status', 'user_subscribe_status', 'user_gender', 
            'user_is_page_or_profile_plus_actor', 'post_id', 'legacy_post_id', 
            'cache_id', 'creation_time', 'readable_creation_time', 'publish_time', 
            'readable_publish_time', 'message', 'privacy_label', 'privacy_type', 
            'viewer_save_state', 'story_save_type', 'like_count', 'reaction_count', 
            'comment_count', 'share_count', 'post_type', 'is_reel', 'story_url', 
            'url', 'collaborator_count', 'story_location', 'content_owner_id', 
            'page_id', 'video_id'
        ]
        
        with open(final_filename, 'w', newline='', encoding='utf-8') as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writeheader()
            for post in all_posts:
                row = {field: post.get(field, '') for field in fieldnames}
                writer.writerow(row)  
        print(f"Individual file saved: {final_filename}")
        exit()
    return all_posts, all_user_ids
    
    
    
def timeline_signal_handler(sig, frame):
    print("\nCtrl+C detected - Saving collected timeline data...")
    timeline_stop_event.set()
    save_timeline_progress()
    print("Timeline data saved. Exiting...")
    sys.exit(0)

def save_timeline_progress():
    global all_timeline_posts
    if all_timeline_posts:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f'timeline_posts_interrupted_{timestamp}.json'
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(all_timeline_posts, f, indent=2, ensure_ascii=False)
        
        print(f"Timeline progress saved to: {filename}")
        return True
    return False

def fetch_timeline_page(user_id, cursor, page_num):
    global token
    if not token:
        return [], None, False
    
    if not user_id or not isinstance(user_id, (str, int)):
        return [], None, False
    url = "https://graph.facebook.com/graphql"   
    headers = {
        'User-Agent': "[FBAN/FB4A;FBAV/486.0.0.66.70;FBBV/653066364;FBDM/{density=2.0,width=720,height=1504};FBLC/en_GB;FBRV/656162831;FBCR/CHINA UNICOM;FBMF/Xiaomi;FBBD/Redmi;FBPN/com.facebook.mahos;FBDV/23106RN0DA;FBSV/9;FBOP/1;FBCA/arm64-v8a:;]",
        'x-fb-rmd': "state=URL_ELIGIBLE",
        'x-fb-connection-type': "WIFI.ETHERNET",
        'x-fb-session-id': "nid=weiQeNYnAtJL;tid=167;nc=0;fc=0;bc=0;cid=34400237dd7edc6676ba2f0d4db9fe45",
        'x-zero-eh': "2,a89d5c8639e0618c27598e3394093faa,AUD3Ln-tEjuC0DTGZg3z88nf9JO4En0jMuVSS4EYMuEkroNtenNWy-7jgRR95VhkTDw",
        'x-fb-friendly-name': "TimelineProfileFeedUnitsPaginatingQuery_At_Connection_Pagination_User_timeline_feed_units_paginating",
        'x-fb-device-group': "419",
        'x-graphql-request-purpose': "fetch",
        'x-tigon-is-retry': "False",
        'x-graphql-client-library': "AtConnection",
        'priority': "u=0",
        'x-fb-background-state': "1",
        'x-fb-net-hni':  str(random.randint(46001,999999)),
        'x-fb-sim-hni': str(random.randint(46001,999999)),
        'authorization': f"OAuth {token}",
        'x-fb-http-engine': "Tigon/Liger",
        'x-fb-client-ip': "True",
        'x-fb-server-cluster': "True",
    }    
    variables = {
    "use_server_thumbnail": False,
    "slideshow_count": 3,
    "skip_groups_unused_fields": False,
    "should_include_mutual_friends": False,
    "should_include_live_trace": False,
    "should_gen_anonymous_actor": True,
    "should_fetch_video_focus": False,
    "should_fetch_thumbnail_in_footer_uri": False,
    "should_fetch_seen_state": False,
    "should_fetch_model_for_thumbnail_frame": False,
    "should_include_next_score": False,
    "should_fetch_meta_ai_sharesheet": False,
    "should_fetch_inline_comments_summary": False,
    "fetch_reply_approximate_position": False,
    "should_fetch_creators_bloks_action": False,
    "should_fetch_closed_captions": False,
    "include_image_preview_payload": False,
    "should_fetch_byoa_fields": False,
    "should_fetch_biz_ai_agent_cta_prompts": False,
    "skip_attachments": False,
    "should_fetch_auto_enhanced_suggestions": False,
    "should_fetch_ads_blingbar_customization_data": False,
    "should_defer_negative_feedback_actions": False,
    "should_defer_hot_comment": False,
    "satp_thumbnail_width": 0,
    "should_fetch_eligible_for_comment_sheet": False,
    "satp_default_image_scale": 1,
    "request_video_chapter": False,
    "show_title_in_titlebar": False,
    "inline_text_delight_comment_enabled": False,
    "backdrop_blur": 50,
    "notes_unified_stories_enabled": False,
    "should_include_live_tile_metadata": False,
    "should_defer_dm_params": False,
    "should_fetch_cix_fragment": False,
    "nodeId": str(user_id),
    "include_live_ring_fields": True,
    "is_from_messenger_thread": False,
    "is_for_try_it_surface": False,
    "feedback_include_cv_related_posts_count": False,
    "include_story_contextual_tray": False,
    "include_shareable_url": False,
    "should_fetch_then_and_now_published_time": False,
    "include_predicted_feed_topics": False,
    "reaction_image_size": None,
    "include_nt_viewer_sheet": False,
    "profile_entry_point": None,
    "disable_inline_follow": False,
    "fetch_watch_topic_info": False,
    "fetch_suggested_replies_cache_hash": False,
    "fetch_answer_agent_id": False,
    "enable_fetching_play_count_from_sfv_context": True,
    "fetch_privacy_value_for_pending_approval_comment": False,
    "fetch_passes_integrity": False,
    "should_fetch_story_share_later_info": False,
    "fetch_contextual_comment_render_style": False,
    "feedback_reactions_floating_effect": False,
    "should_fetch_contextual_action": False,
    "enable_reels_vdd_story_ring": False,
    "enable_reels_metadata_if_reels_unit": False,
    "enable_reels_brs_content_blocklist": False,
    "should_fetch_augment_search_keyword": False,
    "enable_quick_hide_comment": False,
    "enable_pada": False,
    "should_fetch_rms_recommendations": False,
    "remove_viewer_feedback_reaction_info_field": False,
    "is_avatar_cta_in_guide_enabled": False,
    "enable_music_notes_in_stories": False,
    "should_fetch_is_ig_xar_reels_video": False,
    "enable_inline_messaging_composer_on_p_txt_reply": False,
    "should_fetch_gen_ai_deep_dive_cta_suggestions_preview": False,
    "should_defer_top_level_comments": False,
    "enable_fetch_business_content_type": False,
    "hashtag_group_id": None,
    "should_include_story_metadata": False,
    "enable_gql_photo_prefetch": False,
    "fb_shorts_location": "fb_shorts_profile",
    "should_fetch_adaptive_ufi": True,
    "should_fetch_midcard_ranking_tracking_string": False,
    "enable_friendship_status_on_actors": True,
    "should_skip_dating_fields": False,
    "sticker_labels_enabled": False,
    "comment_previews_count": 2,
    "skip_native_profile_picture_fields": False,
    "enable_composer_hint_plugins": False,
    "animated_image_fps": 8,
    "reading_attachment_profile_image_height": 270,
    "animated_image_duration": 1,
    "enable_ai_video_summary": False,
    "should_fetch_video_explore_sub_tab": False,
    "is_ssd_ranking_score_enabled": False,
    "should_fetch_inline_reactions": False,
    "defer_inorganic_buckets": False,
    "android_urls_enabled": False,
    "fetch_story_count": False,
    "should_fetch_thread_info_for_community_chats": True,
    "add_yours_prompt_id": None,
    "should_fetch_is_reshareable_with_filter": False,
    "ad_profile_picture_size": 110,
    "vdd_profile_picture_size": 110,
    "skip_fbstorycard_playlist": False,
    "is_pin_bucket_enabled": False,
    "should_fetch_dubbed_mapping_track": True,
    "restore_bounds_to_location_sticker": False,
    "group_user_story_query_surface": None,
    "enable_bottomsheet_plugins": False,
    "story_media_width": 720,
    "shouldCleanPagesQuery": False,
    "skip_top_level_comments_total_count": True,
    "skip_story_video_thumbnail_image": False,
    "device_key": "",
    "tracking_code": None,
    "maxThreads": 100,
    "enable_short_form_video": False,
    "should_include_location_metadata": False,
    "messenger_source_thread_id": None,
    "disable_mute_unmute": False,
    "include_dm_ad_halo_data": True,
    "should_fetch_ugc_upsell_bloks_component": False,
    "include_viewer_join_state": False,
    "timeline_feed_units_paginating_first": 4,
    "video_channel_id": None,
    "automatic_photo_captioning_enabled": "false",
    "thumbnail_width": 120,
    "skip_top_level_comments_count": False,
    "experimental_inline_fragments": False,
    "should_fetch_is_ppc": False,
    "story_url_format": "mobile",
    "enable_nickname": False,
    "enable_comment_identity_badge": False,
    "vdd_profile_picture_quality": "HIGH",
    "group_id_list": [],
    "should_fetch_award_attachment": False,
    "should_support_shops": False,
    "should_fetch_feedback_for_stories_in_feed": False,
    "skip_group_fields": False,
    "should_defer_play_count_info": False,
    "enable_sponsored_label": False,
    "skip_fetching_video_download_fields": False,
    "enable_groups_meta_ai_feedback": False,
    "inline_replies_count": 1,
    "should_fetch_prefetchable_video_metadata": False,
    "skip_dead_fields": False,
    "include_inform_treatment": True,
    "single_story_id_page_insights": None,
    "fetch_actors_count": 10,
    "should_include_friend_watch_count": False,
    "should_include_first_media": False,
    "enable_stars_deepdive_pill": True,
    "mc_4648017411461611520": False,
    "should_include_friend_metadata": False,
    "thread_fbid": None,
    "should_include_friend_actions": False,
    "should_include_fishbowl_pre_comment_navigation": False,
    "should_include_comment_ufi_info": False,
    "should_include_cix_nt_presentation": False,
    "should_fetch_video_start_scene": False,
    "is_group_user_pending_story": False,
    "notes_enabled": False,
    "enable_civic_comment_composer_hint": False,
    "should_fetch_interesting_top_level_comments": False,
    "is_final_ranking_score_enabled": False,
    "image_low_height": 2048,
    "image_medium_width": 360,
    "include_award_cvd_in_bling_string": False,
    "include_stars_ufi_metadata": True,
    "disable_structured_reporting": False,
    "add_translation_metadata": False,
    "in_channel_eligibility_experiment": False,
    "should_fetch_container_story": False,
    "should_fetch_reels_ads_caption_fragment": False,
    "should_defer_first_media": False,
    "should_fetch_sponsored_bumpers": False,
    "should_fetch_augment_stars": False,
    "disable_friend_deep_dive": False,
    "should_fetch_bling_bar_socket": True,
    "scrubbing": "MPEG_DASH",
    "fetch_viewersheet_accessory_views": False,
    "local_scroll_speed": 0,
    "scale": "2",
    "shouldSkipStoryReply": False,
    "should_include_rate_limit_transparancy_fields": False,
    "request_meetup_all_members": True,
    "should_fetch_imagine_me_cta": False,
    "remove_feedback_information": False,
    "should_fetch_eligibility_for_x_app_follows": False,
    "satp_thumbnail_height": 0,
    "include_page_has_taggable_products": False,
    "msqrd_supported_capabilities": [
        {"name": "multiplane", "value": "multiplane_disabled"},
        {"name": "world_tracker", "value": "world_tracker_enabled"},
        {"name": "xray", "value": "xray_disabled"},
        {"name": "world_tracking", "value": "world_tracking_disabled"},
        {"name": "half_float_render_pass", "value": "half_float_render_pass_enabled"},
        {"name": "multiple_render_targets", "value": "multiple_render_targets_enabled"},
        {"name": "vertex_texture_fetch", "value": "vertex_texture_fetch_enabled"},
        {"name": "render_settings_high", "value": "render_settings_high_enabled"},
        {"name": "body_tracking", "value": "body_tracking_enabled"},
        {"name": "gyroscope", "value": "gyroscope_disabled"},
        {"name": "geoanchor", "value": "geoanchor_disabled"},
        {"name": "scene_depth", "value": "scene_depth_disabled"},
        {"name": "supported_beta_sdk_versions", "value": "189,191"},
        {"name": "segmentation", "value": "segmentation_enabled"},
        {"name": "hand_tracking", "value": "hand_tracking_enabled"},
        {"name": "real_scale_estimation", "value": "real_scale_estimation_disabled"},
        {"name": "hair_segmentation", "value": "hair_segmentation_disabled"},
        {"name": "depth_shader_read", "value": "depth_shader_read_enabled"},
        {"name": "compression", "value": "etc2_compression"},
        {"name": "face_tracker_version", "value": "0"},
        {"name": "supported_sdk_versions", "value": "149.0,150.0,151.0,152.0,153.0,154.0,155.0,156.0,157.0,158.0,159.0,160.0,161.0,162.0,163.0,164.0,165.0,166.0,167.0,168.0,169.0,170.0,171.0,172.0,173.0,174.0,175.0,176.0,177.0,178.0,179.0,180.0,181.0,182.0,183.0,184.0,185.0,186.0,187.0,188.0,189.0,190.0,191.0"}
    ],
    "defer_story_attachments_subattachments": False,
    "non_member_group_id": "",
    "disable_pin_unpin": False,
    "enable_target_media_feedback_important_reactors": True,
    "reaction_image_scale": None,
    "bloks_version": "3711cb070fe0ab5acd59ae663b1ae4dc75db6f0c463d26a232fd9d72a63fb3e5",
    "should_fetch_gen_ai_deep_dive_cta_suggestions": False,
    "fetch_comment_inline_survey": False,
    "show_profiles_for_seen": False,
    "profile_pic_media_type": "image/x-auto",
    "should_fetch_story_viewers": True,
    "msqrd_segmentation_model_version": 100,
    "should_include_group_in_sound_sticker_attachment": True,
    "saved_lists_enabled": False,
    "should_fetch_ig_backed_page": False,
    "should_include_live_fields": False,
    "should_fetch_profile_navigation_info": False,
    "should_fetch_delegate_page_id": False,
    "icon_scale": 1,
    "should_fetch_wem_private_sharing_params": False,
    "should_include_live_media": False,
    "include_affiliate_link_overlay": True,
    "skip_negative_feedback_actions": False,
    "should_include_privacy_targeting": False,
    "storyStatusViewerType": "ACTIVE",
    "should_fetch_page_private_reply_delegate_page_id": False,
    "is_editing_data_enabled": False,
    "should_fetch_important_reactor_profile": False,
    "msqrd_aml_facetracker_model_version": 1,
    "contextual_profile_context": None,
    "should_fetch_reshare_filter_metadata": False,
    "remove_dead_field": False,
    "use_audio_asset_id_new": False,
    "include_cix_screen": True,
    "msqrd_hand_tracking_model_version": 3,
    "include_post_header_simplification": False,
    "is_memorialized": False,
    "show_comment_insights_in_permalink": False,
    "include_feedback_for_reshared_post": False,
    "feed_story_render_location": "timeline",
    "supported_compression_types": ["ZIP", "TAR_BROTLI"],
    "use_default_actor": True,
    "media_type": "image/jpeg",
    "include_ama_feedback_fields": False,
    "is_audio_comment_enabled": False,
    "is_hybrid_tray_enabled": False,
    "include_location_transparency": False,
    "enable_comment_custom_nickname": False,
    "should_include_production_pog_data": False,
    "should_fetch_comment_share_context": False,
    "inspiration_capabilities": [
        {
            "capabilities": [
                {"name": "multiplane", "value": "multiplane_disabled"},
                {"name": "world_tracker", "value": "world_tracker_enabled"},
                {"name": "xray", "value": "xray_disabled"},
                {"name": "world_tracking", "value": "world_tracking_disabled"},
                {"name": "half_float_render_pass", "value": "half_float_render_pass_enabled"},
                {"name": "multiple_render_targets", "value": "multiple_render_targets_enabled"},
                {"name": "vertex_texture_fetch", "value": "vertex_texture_fetch_enabled"},
                {"name": "render_settings_high", "value": "render_settings_high_enabled"},
                {"name": "body_tracking", "value": "body_tracking_enabled"},
                {"name": "gyroscope", "value": "gyroscope_disabled"},
                {"name": "geoanchor", "value": "geoanchor_disabled"},
                {"name": "scene_depth", "value": "scene_depth_disabled"},
                {"name": "supported_beta_sdk_versions", "value": "189,191"},
                {"name": "segmentation", "value": "segmentation_enabled"},
                {"name": "hand_tracking", "value": "hand_tracking_enabled"},
                {"name": "real_scale_estimation", "value": "real_scale_estimation_disabled"},
                {"name": "hair_segmentation", "value": "hair_segmentation_disabled"},
                {"name": "depth_shader_read", "value": "depth_shader_read_enabled"},
                {"name": "compression", "value": "etc2_compression"},
                {"name": "face_tracker_version", "value": "0"},
                {"name": "supported_sdk_versions", "value": "149.0,150.0,151.0,152.0,153.0,154.0,155.0,156.0,157.0,158.0,159.0,160.0,161.0,162.0,163.0,164.0,165.0,166.0,167.0,168.0,169.0,170.0,171.0,172.0,173.0,174.0,175.0,176.0,177.0,178.0,179.0,180.0,181.0,182.0,183.0,184.0,185.0,186.0,187.0,188.0,189.0,190.0,191.0"}
            ],
            "type": "MSQRD_MASK",
            "version": 191
        },
        {
            "type": "FRAME",
            "version": 1
        },
        {
            "capabilities": [
                {"name": "multipass", "value": "true"}
            ],
            "type": "SHADER_FILTER",
            "version": 1
        }
    ],
    "should_fetch_video_type": False,
    "include_ban_block_fields_for_pplus": False,
    "enable_copy_text_bottomsheet_plugins": False,
    "angora_attachment_cover_image_size": 960,
    "include_comment_depth": False,
    "include_target_group_info": False,
    "activity_count": 1,
    "enable_reels": False,
    "defer_eligible_actors_fetch": False,
    "enable_watch_interests_v2": False,
    "should_fetch_ats_nt_view": False,
    "is_work_build": False,
    "include_rex_count": False,
    "should_include_total_unseen_count": False,
    "is_comment_sharing_enabled": False,
    "should_fetch_emoji_fallback": False,
    "msqrd_xray_model_version": 2,
    "slideshow_enabled": False,
    "enable_important_reactors": True,
    "skip_sample_entities_fields": False,
    "supported_model_compression_types": ["TAR_BROTLI", "NONE"],
    "include_local_community_info": False,
    "should_fetch_is_reels_video": False,
    "include_fb_stories_bucket": False,
    "include_new_viewer_list": False,
    "include_social_context": False,
    "enabled_app_rating": False,
    "viewersheet_type": "DEFAULT",
    "should_fetch_subscribe_status_for_x_app_follows": False,
    "enable_mute_unmute_cvd_optimization": False,
    "comment_previews_profile_picture_width": None,
    "auto_enhanced_suggestions_input": None,
    "use_native_entrypoint_for_stars_on_reels": True,
    "fb_shorts_group_author_picture_size": 110,
    "enable_rta_in_feed_guide": False,
    "include_comment_direct_parent": False,
    "include_client_rec": False,
    "milan_attribution_enabled": False,
    "num_faceboxes_and_tags": 50,
    "skip_inorganic_buckets": False,
    "should_include_video_captions": False,
    "image_scale": 1,
    "comment_previews_profile_picture_height": None,
    "is_pass1_ranking_score_enabled": False,
    "image_medium_height": 2048,
    "include_stars_banner_overlay": False,
    "image_low_width": 240,
    "image_large_aspect_width": 720,
    "fetch_debug_info": False,
    "frame_scale": "2",
    "image_large_aspect_height": 376,
    "should_include_is_bucket_locked": False,
    "enable_edit_comment_bottomsheet_plugins": False,
    "should_fetch_auto_dubbing_in_progress": True,
    "fetch_attached_feed_unit": False,
    "should_include_future_of_feed_info": False,
    "image_high_width": 720,
    "is_unified_stories_buckets_enabled": False,
    "enable_avatar_personified_reactions": False,
    "enable_delete_comment_bottomsheet_plugins": False,
    "enable_inline_comment_with_dwell_time": False,
    "enable_conversation_starter": False,
    "skip_playlist_field": False,
    "should_skip_unseen_count": False,
    "include_gql_story_component_fragment": True,
    "action_location": "profile",
    "hoisted_comments": [],
    "enable_hide_unhide_bottomsheet_plugins": False,
    "include_dead_graphql_fields": True,
    "load_redundant_fields": False,
    "fetch_profile_pic_expiration_information": False,
    "should_defer_nfa": False,
    "ar_effect_capabilities": [],
    "should_fetch_collaborators_from_story": False,
    "fetch_messenger_contact": False,
    "should_include_age_restricted_flag": False,
    "remove_unused_graphql_fields_group_composer_traits": False,
    "fetch_bucket_content_hash": False,
    "enable_fetch_group_reportable_type": False,
    "query_for_can_be_invited_by_viewer": False,
    "should_include_expiration_time": False,
    "enable_pymk_on_toh": False,
    "page_profile_image_size_experiment": 150,
    "enable_ban_author_bottomsheet_plugins": False,
    "should_fetch_story_field": False,
    "enable_takeover_for_stars_pill": True,
    "enable_group_story_fragment": False,
    "fetch_contextual_profile_group_id": False,
    "should_fetch_inline_comment_number_of_line": False,
    "include_ranking_signals": False,
    "enable_glado_ads": False,
    "include_image_ranges": True,
    "dont_fetch_video_social_context": False,
    "fishbowl_inline_comment_ordering_navigation_enabled": False,
    "thumbnail_height": 120,
    "fetch_facts": False,
    "strip_notif_story": False,
    "show_timewall": False,
    "should_fetch_video_preview": False,
    "should_prefetch_comments_in_fb_shorts": False,
    "enable_cover_photo": False,
    "angora_attachment_profile_image_size": 80,
    "should_fetch_hot_comment": False,
    "enable_user_signals_in_comments": False,
    "should_defer_fetch_reels_ads": True,
    "timeline_feed_units_paginating_at_stream_use_customized_batch": False,
    "should_fetch_fb_shorts_story_in_video_attachment": False,
    "should_fetch_description_translation": False,
    "omit_unseen_stories": False,
    "should_include_message_styling_info": False,
    "fetch_suggested_replies_show_above_ufi": False,
    "enable_soft_removal_bottomsheet_plugins": False,
    "fetch_remix_feedback_metadata": True,
    "single_story_id": None,
    "should_fetch_video_focus_point": False,
    "enable_download": False,
    "enable_soft_impersonation_subtitle": False,
    "should_include_follow_and_subscribe_status": False,
    "should_fetch_social_context_gysj": False,
    "image_high_height": 2048,
    "should_fetch_birthday_avatar_nt_action": True,
    "should_fetch_rta_feedback_post_id": False,
    "should_fetch_notif_token": False,
    "msqrd_instruction_image_height": 200,
    "enable_hd": True,
    "enable_state_controlled_media_tag": False,
    "fetch_presence_eligible": False,
    "include_marketplace_ads_fields": False,
    "fetch_fields_for_entity_bundle_controls": False,
    "enable_adaptive_media_prefetching": False,
    "fetch_video_title_from_media": False,
    "should_fetch_social_proof_private_share_count": False,
    "is_music_comment_enabled": False,
    "enable_comment_reputation_system_community_awards": False,
    "comment_previews_include_attachments": False,
    "enable_cix_screen_rollout": True,
    "should_fetch_playable_duration": False,
    "disable_story_menu_actions": False,
    "viewers_all_page_size": 5,
    "enable_private_reply": True,
    "include_pinned_reels": False,
    "include_comment_markdown": False,
    "enable_comment_shares": False,
    "website_preview_enabled": False,
    "disable_goodwill_from_comments": False,
    "should_include_live_ring_fields": False,
    "fetch_cix_screen_nt_payload": True,
    "should_defer_post_loop_params": False,
    "should_fetch_social_proof_reshare_count": False,
    "news_feed_only": False,
    "fetch_fbc_header": True,
    "enable_watch_control_feedback_list": False,
    "enable_fetching_play_count_from_attachment": False,
    "fetch_privacy_value_for_declined_comment": False,
    "is_engagement_state": False,
    "device_type": "23106RN0DA",
    "should_fetch_social_proof_combined_share_count": False,
    "skip_story_promotions_info": False,
    "include_viewers_first_page": False,
    "enable_comment_covers": False,
    "enable_add_icon": True,
    "num_friend_presence": 3,
    "ad_id": None,
    "enable_comment_voting": False,
    "device": "",
    "enable_reactions_dock_message": False,
    "augment_type_name": None,
    "session_scroll_speed": 0,
    "inline_text_bolding_comment_enabled": False,
    "story_media_height": 1115,
    "default_image_scale": "2",
    "fetch_anon_satp_data": False,
    "minutiae_image_size_large": 1,
    "is_sound_sticker_comment_enabled": False,
    "comment_previews_order": "admin_first",
    "goodwill_small_accent_image": 72,
    "should_fetch_thumbnail_frame_pts": False,
    "include_fb_shorts_original_audio": True,
    "should_include_animated_image": False,
    "restore_all_removed_fields_wave1": False,
    "group_user_story_type": None,
    "disable_commerce_profile_routing": False,
    "should_fetch_group_anonymous_post_info": True,
    "enable_story_ring": False,
    "should_fetch_high_quality_profile_picture": False,
    "skip_actor_story_status_fields": False,
    "should_include_personalized_ufi": True,
    "place_list_max_count": 50,
    "referral_source_augment_profile_id": None,
    "should_include_story_play_duration": False,
    "size_style": "contain-fit",
    "should_fetch_cutover_info": False,
    "include_recommendation_ugc_description": False,
    "enable_comment_private_reply": False,
    "privacy_filter_level": "ALL",
    "enable_comment_reply_bottomsheet_plugins": False,
    "enable_query_add_ats_after_self_view": False,
    "should_show_presence_indicator": False,
    "include_description": False,
    "disable_author_with_member_profile": False,
    "should_fetch_disable_3d_motion_setting": False,
    "device_id": "",
    "should_inclue_archive_owner_data": False,
    "profile_image_size": 80,
    "enable_post_reputation_system_community_awards": False,
    "enable_additional_profiles_comment_composer_hint": False,
    "should_fetch_reels_default_thumbnail": False,
    "include_comments_api_top_level_count": True,
    "include_restriction_notice": False,
    "remove_attachment_feedback": False,
    "tagged_in_only": False,
    "should_fetch_pymk_suggestions": False,
    "should_fetch_action_chip_search_keyword": False,
    "enable_comment_reputation_system_comment_signals": False,
    "include_comment_can_viewer_report": False,
    "enable_single_image_ads": False,
    "should_fetch_unfollow_option": False,
    "should_fetch_image_blurred": False,
    "skip_work_info_fields": False,
    "reading_attachment_profile_image_width": 180,
    "should_fetch_adaptive_ufi_inline_comments": False,
    "stars_viewer_eligibility": None,
    "post_promotion_info_perm_action": "CREATE_ADS",
    "enable_watch_interests": False,
    "dont_load_templates": False,
    "should_include_close_score": False,
    "msqrd_instruction_image_width": 200,
    "enable_fetch_should_show_play_count": False,
    "include_viewers_all": False,
    "nt_context": {
        "bloks_version": "3711cb070fe0ab5acd59ae663b1ae4dc75db6f0c463d26a232fd9d72a63fb3e5",
        "theme_params": [],
        "is_flipper_enabled": False,
        "debug_tooling_metadata_token": None,
        "is_push_on": True,
        "pixel_ratio": 2,
        "styles_id": "cfe75e13b386d5c54b1de2dcca1bee5a",
        "using_white_navbar": True
    },
    "should_fetch_full_relevant_comments": True,
    "include_owning_profile_metadata": False,
    "enable_author_reactions": False,
    "should_fetch_fallback_actions": True,
    "enable_reply_to_author": False,
    "paginationPK": str(user_id),
    "should_include_stars_vod_ticker": False,
    "timeline_feed_units_paginating_after_cursor": cursor if cursor else "",
   
}
    payload = {
    'method': "post",
    'pretty': "false",
    'format': "json",
    'server_timestamps': "true",
    'locale': "user",
    'purpose': "fetch",
    'fb_api_req_friendly_name': "TimelineProfileFeedUnitsPaginatingQuery_At_Connection_Pagination_User_timeline_feed_units_paginating",
    'fb_api_caller_class': "AtConnection",
    'client_doc_id': "171348935215106064677033900745",
    'fb_api_client_context': json.dumps({"client_connection_size": 3}),
    'variables': json.dumps(variables),
    'fb_api_analytics_tags': json.dumps(["At_Connection", "pagination_framework:@connection", "GraphServices"]),
    'client_trace_id': "8b4a8434-7ebe-4f01-bbe8-63ffd337f8ac"
}

    try:
        response = requests.post(url, data=payload, headers=headers, timeout=30)
        response.raise_for_status()
        data = response.json()
        
        if 'errors' in data:
            return [], None, False
        
        if 'data' not in data:
            return [], None, False
        
        user_data = data['data'].get('fetch__User')
        if not user_data:
            return [], None, False
            
        timeline_data = user_data.get('timeline_feed_units')
        if not timeline_data:
            return [], None, False
            
        edges = timeline_data.get('edges', [])
        page_info = timeline_data.get('page_info', {})
        
        posts = []
        for edge in edges:
            node = edge.get('node')
            if not node:
                continue
                
            feedback_data = node.get('feedback', {})
            actors = node.get('actors', [])
            
            likes_count = feedback_data.get('likers', {}).get('count', 0)
            comments_count = feedback_data.get('top_level_comments', {}).get('count', 0)
            shares_count = feedback_data.get('reshares', {}).get('count', 0)
            post_text = node.get('message', {}).get('text', '')
            
            creation_time = node.get('creation_time')
            post_date = datetime.fromtimestamp(creation_time).strftime('%Y-%m-%d %H:%M:%S') if creation_time else 'N/A'
            
            publisher_name = actors[0].get('name', '') if actors else ''
            post_url = node.get('url', '')
            
            post_data = {
                'user_id': user_id,
                'likes_count': likes_count,
                'comments_count': comments_count,
                'shares_count': shares_count,
                'post_text': post_text,
                'post_date': post_date,
                'publisher_name': publisher_name,
                'post_url': post_url,
                'page_num': page_num
            }
            posts.append(post_data)
        
        next_cursor = page_info.get('end_cursor') if page_info.get('has_next_page') else None
        return posts, next_cursor, True
        
    except Exception as e:
        return [], None, False
        
        
        
        
        
def scrape_timeline_for_user(user_id, max_pages_per_user=50):
    all_user_posts = []
    cursor = None
    page_num = 1
    empty_pages = 0
    max_empty = 3
    
    with tqdm(total=max_pages_per_user, desc=f"{blue}User {green}{user_id[:8]}..{default}", leave=False) as pbar:
        while page_num <= max_pages_per_user and empty_pages < max_empty:
            posts, next_cursor, success = fetch_timeline_page(user_id, cursor, page_num)
            
            if success and posts:
                all_user_posts.extend(posts)
                empty_pages = 0
                pbar.set_postfix({'posts': len(all_user_posts)})
            else:
                empty_pages += 1
            
            if next_cursor:
                cursor = next_cursor
                page_num += 1
                pbar.update(1)
            else:
                break
            if timeline_stop_event.is_set():
                break
    
    return all_user_posts
    
    
    
def scrape_timelines_from_user_ids(user_ids, max_pages_per_user=20):
    global all_timeline_posts
    
    if not user_ids:
        print("No user IDs to scrape timelines from.")
        return
    
    print(f"\nStarting timeline scraping for {len(user_ids)} user profiles")
    print("Press Ctrl+C to stop and save progress")
    
    signal.signal(signal.SIGINT, timeline_signal_handler)
    
    all_timeline_posts = []
    total_posts_collected = 0
    
    with tqdm(total=len(user_ids), desc="\033[1;96mScraping users\033[0m") as main_pbar:
        for user_id in user_ids:
            if timeline_stop_event.is_set():
                break
                
            user_posts = scrape_timeline_for_user(user_id, max_pages_per_user)
            total_posts_collected += len(user_posts)
            all_timeline_posts.extend(user_posts)
            
            main_pbar.set_postfix({'total_posts': total_posts_collected})
            main_pbar.update(1)
    
    if all_timeline_posts:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f'timeline_posts_complete_{timestamp}.json'
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(all_timeline_posts, f, indent=2, ensure_ascii=False)
        
        print(f"\nTimeline scraping complete!")
        print(f"Total timeline posts collected: {len(all_timeline_posts)}")
        print(f"Saved to: {filename}")
        
        if all_timeline_posts:
            total_likes = sum(post['likes_count'] for post in all_timeline_posts)
            total_comments = sum(post['comments_count'] for post in all_timeline_posts)
            total_shares = sum(post['shares_count'] for post in all_timeline_posts)
            
            print(f"Total likes: {total_likes}")
            print(f"Total comments: {total_comments}")
            print(f"Total shares: {total_shares}"); exit()
    else:
        print("No timeline posts collected.")

if __name__ == "__main__":
    show_login_menu()
