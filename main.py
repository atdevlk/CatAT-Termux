import os

os.system("clear")
os.system("bash banner.sh")
name = input(f"\033[42mEnter Your Name For Banner:\033[0m ")
shell = input(f"\033[42mEnter Your Name For Command Prompt:\033[0m ")

print(f"\033[32mCheck install ?\033[0m")
os.system("pkg install figlet")
os.system("pkg install python")
os.system("pip install lolcat")
print(f"\033[32mWait.... \033[0m")
shell_res= f'PS1="@{shell}\e[91m]>> \e[0m\]"'
os.system("mv at-termux.sh /data/data/com.termux/files/usr/etc")
os.system(f"echo 'clear' >> ~/.bashrc")
os.system(f"echo 'bash /data/data/com.termux/files/usr/etc/at-termux.sh' >> ~/.bashrc")
os.system(f"echo 'figlet {name} |lolcat' >> ~/.bashrc")
os.system(f"echo '{shell_res}' >> ~/.bashrc")
os.system("source ~/.bashrc")

print(f"\033[32mexit and come back\033[0m")
