#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
更新TikTok和抖音的Cookie脚本
此脚本可以从用户的浏览器中获取最新的Cookie并更新到配置文件中
"""

import os
import sys
import yaml
import browser_cookie3
from crawlers.utils.utils import split_dict_cookie

def get_cookies_from_browser(browser_name, domain):
    """从浏览器获取指定域名的Cookie"""
    print(f"正在从{browser_name}浏览器获取{domain}的Cookie...")
    try:
        # 尝试获取Cookie
        if browser_name.lower() == "chrome":
            cj = browser_cookie3.chrome(domain_name=domain)
        elif browser_name.lower() == "firefox":
            cj = browser_cookie3.firefox(domain_name=domain)
        elif browser_name.lower() == "safari":
            cj = browser_cookie3.safari(domain_name=domain)
        elif browser_name.lower() == "edge":
            cj = browser_cookie3.edge(domain_name=domain)
        elif browser_name.lower() == "brave":
            cj = browser_cookie3.brave(domain_name=domain)
        else:
            print(f"不支持的浏览器: {browser_name}")
            return None
        
        # 转换为字典并过滤
        cookie_dict = {c.name: c.value for c in cj if c.domain.endswith(domain)}
        
        if not cookie_dict:
            print(f"未找到{domain}的Cookie，请先在浏览器中登录{domain}")
            return None
        
        # 转换为字符串格式
        cookie_str = split_dict_cookie(cookie_dict)
        print(f"成功获取{domain}的Cookie")
        return cookie_str
        
    except Exception as e:
        print(f"获取Cookie时出错: {e}")
        return None

def update_config_file(config_path, cookie_value, platform):
    """更新配置文件中的Cookie"""
    print(f"正在更新{platform}的配置文件...")
    try:
        # 读取配置文件
        with open(config_path, 'r', encoding='utf-8') as f:
            config = yaml.safe_load(f)
        
        # 更新Cookie
        if platform == "tiktok":
            config['TokenManager']['tiktok']['headers']['Cookie'] = cookie_value
        elif platform == "douyin":
            config['TokenManager']['douyin']['headers']['Cookie'] = cookie_value
        else:
            print(f"不支持的平台: {platform}")
            return False
        
        # 写回配置文件
        with open(config_path, 'w', encoding='utf-8') as f:
            yaml.dump(config, f, allow_unicode=True, default_flow_style=False)
        
        print(f"成功更新{platform}的配置文件")
        return True
        
    except Exception as e:
        print(f"更新配置文件时出错: {e}")
        return False

def main():
    # 获取脚本所在目录的绝对路径
    script_dir = os.path.dirname(os.path.abspath(__file__))
    
    # 定义配置文件路径
    tiktok_config_path = os.path.join(script_dir, 'crawlers', 'tiktok', 'web', 'config.yaml')
    douyin_config_path = os.path.join(script_dir, 'crawlers', 'douyin', 'web', 'config.yaml')
    
    # 检查配置文件是否存在
    if not os.path.exists(tiktok_config_path):
        print(f"TikTok配置文件不存在: {tiktok_config_path}")
    if not os.path.exists(douyin_config_path):
        print(f"抖音配置文件不存在: {douyin_config_path}")
    
    # 获取用户选择的浏览器
    print("请选择您使用的浏览器：")
    print("1. Chrome")
    print("2. Firefox")
    print("3. Safari")
    print("4. Edge")
    print("5. Brave")
    
    browser_choice = input("请输入浏览器编号 (1-5): ")
    browser_map = {
        '1': 'chrome',
        '2': 'firefox', 
        '3': 'safari',
        '4': 'edge',
        '5': 'brave'
    }
    
    browser_name = browser_map.get(browser_choice)
    if not browser_name:
        print("无效的浏览器选择")
        return
    
    # 获取TikTok Cookie
    if os.path.exists(tiktok_config_path):
        tiktok_cookie = get_cookies_from_browser(browser_name, 'tiktok.com')
        if tiktok_cookie:
            update_config_file(tiktok_config_path, tiktok_cookie, 'tiktok')
    
    # 获取抖音 Cookie
    if os.path.exists(douyin_config_path):
        douyin_cookie = get_cookies_from_browser(browser_name, 'douyin.com')
        if douyin_cookie:
            update_config_file(douyin_config_path, douyin_cookie, 'douyin')
    
    print("\nCookie更新完成！请重启服务以应用新的Cookie。")
    print("运行以下命令重启服务：")
    print("cd /Users/Zhuanz/dy/Douyin_TikTok_Download_API && source .venv/bin/activate && python start.py")

if __name__ == "__main__":
    main()