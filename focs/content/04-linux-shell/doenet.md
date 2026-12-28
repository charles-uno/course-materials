# Linux Shell

> **Follow these instructions carefully. Getting this set up correctly is crucial for your work in this course. If you get stuck at a step, or encounter something confusing, please check with Prof Fyfe or the TA (in class, office hours, or email) before proceeding.**

> **Be gentle when handling the Raspberry Pi board! It is easy to damage. That's why we have a case for it.**

The check boxes are intended to help you track your progress through this lab, and for your instructor to verify that all students have successfully completed the set up. Please do not check the box unless you have successfully completed that step!

## Raspberry Pi Assembly

### Exercise 1: Confirm Kit Contents

Confirm that you have the following components:

1. Black hard plastic case for the Pi board
2. Nonslip clear nubs (may be inside the case)
3. Raspberry Pi 4 board in box
4. Heat sinks in small bag
5. USB-C to wall power block
6. USB to Ethernet "dongle" adapter
7. Short Ethernet cable
8. USB-C to USB adapter
9. MicroSD card in small bag
10. Zippered soft-sided case for the kit

*[Image: Raspberry Pi Kit Contents (`Raspberry_Pi_Kit_Contents2.jpg`)]*

- [x] Check this box when you have successfully completed the previous step.

### Exercise 2: Attach heat sinks to your Pi

- Remove the Pi from its box
- Remove the heat sinks from the plastic bag
- Remove the blue sticker from each heat sink and apply to the chips as shown

*[Image: Heat sinks next to Raspberry Pi Board (`Heat Sinks and Board.jpeg`)]*

*[Image: Heat sinks on Raspberry Pi Board (`Heat Sinks on Board.jpeg`)]*

- [x] Check this box when you have successfully completed the previous step.

### Exercise 3: Insert the SD card

Insert the MicroSD card into the slot on the Pi. It will stick out a bit.

*[Image: MicroSD Card next to Raspberry Pi Board (`MicroSD and Board.jpg`)]*

*[Image: MicroSD Card in Raspberry Pi Board (`MicroSD in Board.jpg`)]*

- [x] Check this box when you have successfully completed the previous step.

### Exercise 4: Attach nonstick nubs

Attach the clear nonstick nubs to the bottom of the black plastic case.

*[Image: Case with feet (`Case with feet.jpeg`)]*

- [x] Check this box when you have successfully completed the previous step.

### Exercise 5: Put the Pi into its case

Press the Pi board into the black plastic case. Do not force it! If it doesn't seem to fit, confirm that everything is facing the right way.

*[Image: Pi Board next to Case (`Pi Board next to Case.jpeg`)]*

*[Image: Pi Board in Case (`Pi Board in Case.jpeg`)]*

Attach the lid to the case. Again, do not force it. The lid is not symmetrical.

- [x] Check this box when you have successfully completed the previous step.

### Exercise 6: Plug it in

Connect your Pi to power. Make sure to use the provided power block.

1. A red light should appear, indicating that power is connected to the Pi
2. A green light should flash, indicating that the Pi operating system is booting

Wait until the green light flashing stops, before proceeding to the next step.

- [x] Check this box when you have successfully completed the previous steps.

### Exercise 7: Connect Ethernet Cord

*[Image: Raspberry Pi Connection Cables (`Raspberry Pi Connection Cables.jpeg`)]*

Connect one end of the ethernet cord (2 in the picture above) to the Pi and the other end to your laptop. If your laptop does not have an ethernet port, use the USB-to-ethernet dongle (3). Depending on your laptop, you may also need the USB-to-USB3 dongle (4). The photo below shows the setup using both dongles.

*[Image: Raspberry Pi Connected to Laptop (`Raspberry Pi Connected to Laptop.jpeg`)]*

- [x] Check this box when you have successfully completed the previous step.

## Laptop Setup

### Exercise 1: Verify the connection

Windows:

- Start > Control Panel > Network and Internet
- Once your laptop connects to the Pi (this may take a minute or so), you may see a popup window about selecting a network location. You can select Home Network or choose the red X at the top right of the window to exit that popup

Mac:

- System Settings > Network
- If using an ethernet port on your Mac, the Ethernet port should move to the top and show that it is connected
- If using the kit's USB-Ethernet dongle, "USB 10/100/1000 LAN" should move near the top of the list and show a green connection status. Yellow may be ok too. The connection may take a minute or so to complete
- Note for dongle only: If "USB 10/100/1000 LAN" doesn't appear in the list, download the driver for "SKU 202023" from <http://www.cablematters.com/cs-Downloads.aspx>

Linux:

After a moment, a two-arrow icon should show in the upper right toolbar. This indicates a wired connection to the Pi.

- [x] Check this box when you have successfully completed the previous step.

### Exercise 2: Fix your wifi!

You may have noticed that your laptop can no longer access WiFi when you are connected to your Raspberry Pi. This happens because most devices default to the ethernet connection if present. We want to default to Wifi instead.

Mac:

1. System Settings > Network. You should see a list of connection interfaces
2. Click the "..." underneath the list and select "Set Service Order"
3. A small window should pop up. Click and Drag Wi-Fi to be above USB 10/100/1000 LAN. Click OK, and then click Apply

Windows:

1. Ensure your Pi is plugged in and connected to your laptop
2. Enter the Network and Sharing Center
3. Click Change Adapter Settings
4. Press the "Alt" Key
5. Hover Over Advanced, then click Advanced Settings
6. Now click on the Wi-Fi Interface. Use the arrows to move its priority above Ethernet

Windows (if the above does not work):

1. Ensure your Pi is plugged in and connected to your laptop
2. Enter the Network and Sharing Center
3. Change Adapter Settings > Your Wifi Adapter > Properties > TCP/IPv4 > Advanced
4. Uncheck Automatic Metric - put "1" Inside the box
5. Press Okay
6. Now go to your Ethernet Adapter > Properties > TCP/IPv4 > Advanced
7. Uncheck Automatic Metric - put "2" inside the box
8. Press Okay

Ubuntu:

- See this FAQ: <https://askubuntu.com/questions/263572/can-i-use-wi-fi-and-cable-ethernet-networking-at-same-time>; Use the third answer down that concerns the Ubuntu Network Manager

- [x] Check this box when you have successfully completed the previous steps.

### Exercise 3: Install VSCode

Install VSCode on your laptop: <https://code.visualstudio.com/download>

- [x] Check this box when you have successfully completed the previous step.

### Exercise 4: Install remote SSH extension

Your laptop may already come with a SSH client pre-installed. If not, you may first need to install one. More info: <https://code.visualstudio.com/docs/remote/troubleshooting#_installing-a-supported-ssh-client>

*[Image: VSCode Remote SSH Extension (`vscode-remote-ssh.png`)]*

- [x] Check this box when you have successfully completed the previous step.

### Exercise 5: Confirm SSH access

Open VSCode. Open a terminal using Terminal > New Terminal (or drag it up from the bottom margin). Enter:

```
ssh pi@raspberrypi.local
```

The default password is `raspberry`.

If this is your first time connecting to the Pi, a warning will appear. It may warn you about man-in-the-middle attacks. Dismiss that. You trust the Pi.

Troubleshooting resources:

- Try username `kiwi`, password `blueberry`
- Instead of `raspberrypi.local`, try to connect to `172.27.0.254`
- On a Mac, you may need to configure internet sharing. See [here](https://raspberrypi-guide.github.io/networking/create-direct-ethernet-connection)

- [x] Check this box when you have successfully completed the previous steps.

## Configure the Pi

### Exercise 1: Update the password for the Pi root account

The `pi` user has permission to access any data and change any setting. We don't want to leave it sitting around with the default password.

- Ensure you are connected to your Pi via SSH
- Run `passwd`. Enter the current password. Enter a new password. It's fine to use your St Olaf password if you want one less thing to remember
- Logout: `logout`
- Log back in using the new password to make sure it works

- [x] Check this box when you have successfully completed the previous steps.

### Exercise 2: Create a personal account on the Pi

The default `pi` user is for maintenance. Let's create a new user for our coding exercises.

- Ensure you are connected to your Pi via SSH
- Create a new account: `sudo useradd -m -s /bin/bash username`
  Use your St Olaf username, eg `fyfe1`
- Set the password for your new account: `sudo passwd username`
  Use your St Olaf password. It's ok if this is the same password as the `pi` account.
- Give your personal account sudo permissions: `sudo usermod -G sudo -a username`
- Log out of the Pi: `logout`
- Log in as your personal account: `ssh username@raspberrypi.local`
- Confirm who you are logged in as: `whoami`
- Confirm it again: `echo $USER`

NOTE: you will be using your personal account for all the work in this course. It's important that the username match your St Olaf username so the TA can keep track of you. However! This account is not linked to your St Olaf account. Updating your St Olaf password will not update the password on the Pi. You'll have to do that manually with `passwd`

- [x] Check this box when you have successfully completed the previous steps.

### Exercise 3: Add host to VSCode

Configure VSCode to connect to the personal account on your Pi. This will save you the trouble of entering your password every time you connect. VSCode also provides a nice UI for editing files: text editor, terminal, file view, etc.

*[Image: Screenshot of remote SSH setup in VSCode (`remote-ssh-add-connection.png`)]*

- Click the button as shown to add a new connection. The connection address is the same as when you use SSH: `username@raspberrypi.local`.
- Connect. You might have to wait a minute the first time while VSCode gets set up
- Create a new file on the Pi: `code /tmp/foobar`
- Save the new file
- Open a new VSCode window *without* the remote connection. Open a terminal. Confirm that you can see the file on the Pi: `ssh username@raspberrypi.local 'ls -l /tmp/foobar'`

- [x] Check this box when you have successfully completed the previous steps.

## Power Cycling the Pi

### Exercise 1: Shut down the Pi

- Ensure you are in a terminal connected to the Pi
- Run: `sudo shutdown -h now`
- Wait about 10 seconds for the OS to shut down before unplugging

The `-h` flag halts the Pi hardware. If you use `-r` instead, the Pi will reboot.

NOTE: you can also shut down the Pi by unplugging it. **I don't recommend it.** If you unplug while a process is writing data to the SD card, you may corrupt the card. If that happens, all data on the card is lost. You have to wipe it and start over.

- [x] Check this box when you have successfully completed the previous steps.

### Exercise 2: Power up the Pi

- Connect the power cord to your Pi
- Connect the Pi to your laptop via ethernet (if not already connected)
- Check the network settings. You should see the connection turn from red to green
- Open VSCode. Go to the remote connections tab. Connect to the Pi

If you are unable to connect to your Pi after power cycling, something probably went wrong in the setup steps above.

- [x] Check this box when you have successfully completed the previous steps.

## Setting up your csgit repo

### Exercise 1

To create your CSGit repo, you need to access your course group. There are two ways to achieve this:

- Check your email for an invitation to join your course group
- Otherwise, navigate to [csgit.stolaf.edu](http://csgit.stolaf.edu). Navigate to the LDAP tab and sign in with your St Olaf username (not email) and password.

NOTE: Connecting to csgit requires you to be on the St Olaf network. If you're off campus, connect to the VPN first.

*[Image: Log in screen for csgit (`1_csgit_login.png`)]*

Once you have signed in, navigate to Groups > HD-241 > S26. From there, you should see a screen like this:

*[Image: CSGit group for Hardware Design (`2_csgit_group.png`)]*

Click the blue "New Project" button on the right side of the screen. Then click "Create blank project" on the subsequent screen. You will arrive at a screen that looks like this:

*[Image: CSGit screen to create project (`3_create_project.png`)]*

On this screen, you only need to give your project a name. Make your project name your St Olaf username, eg `fyfe1`. **DO NOT** use your full name, email address, etc. Do not change any other settings. Click "Create Project". You should then see a screen that looks like this:

*[Image: CSGit project screen (`4_csgit_project.png`)]*

On the left sidebar, go to Manage > Members > Invite Members:

*[Image: CSGit Invite members screen (`6_invite_members.png`)]*

1. Add your St Olaf username
2. Change role to Maintainer
3. DO NOT add an Access expiration date
4. Click Invite

That's it! You now have created your course repo!

- [x] Check this box when you have successfully completed the previous steps.

### Exercise 2: Configure git on your Pi

Otherwise it'll yell at you when you try to connect to csgit.

```
git config --global user.email username@stolaf.edu
git config --global user.name "your full name"
git config --global receive.denyCurrentBranch warn
```

- [x] Check this box when you have successfully completed the previous steps.

### Exercise 3: Create SSH keys on your Pi

This allows you to connect to csgit securely. This is similar to what VSCode is doing under the hood when it connects from your laptop to your Pi.

```
ssh-keygen -t rsa
```

This command will print a series of prompts. Keep pressing enter/return as it prompts for input. DO NOT ENTER ANYTHING.

Confirm you now have a public key:

```
~/.ssh/id_rsa.pub
```

The output should look something like this:

```
ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAABAQD1eHUPVNztOF4awQFbDXXVfJ9fL5sU/ZHxX9SBDnBhE9Zrrbfts0/wEAy46xRPj1uxyIV09566KHQDTIP24XjpiRa7EkOLL/UQTfHOwN+OMsck2/mXcW7GFjChpskykuTkUE4O9F5RnU5IrNdyRvX1/kSiZlFquR4Itg1OUDXfZQxyVx7z+jVLay4rd8Zyirfhf93yfi36SOTx/y6SDCKOrcEHTzwADMyUAo6+U2RWPWYx0GsRVfo637p+EbR+o0ztBGMU32h75mqG87qGtgeJN+rvz9RpnGjMob2PeFp/IGs7+qE+9R55d0uyZzJp6EDjtnJ5W2Br2mq8wwvXzt9Z lynn5@raspberrypi
```

- [x] Check this box when you have successfully completed the previous steps.

### Exercise 4: Add your SSH key to your repo

- Navigate to [csgit.stolaf.edu](http://csgit.stolaf.edu) and log in if necessary
- Click the icon (or yourself) in the top right corner
- Preferences > SSH Keys > Add new key
- Copy-paste the contents of `.ssh/id_rsa.pub` into the box. You do not need an expiration date
- Save the key

- [x] Check this box when you have successfully completed the previous steps.

### Exercise 5: Clone your repo to the Pi

- Ensure you are connected to your Pi as your personal user
- Open the file: `code ~/.ssh/config`
- Enter the following, using your username in place of *username*:

  ```
  Host https://csgit.stolaf.edu
  Hostname csgit.stolaf.edu
  User username
  IdentityFile /home/username/.ssh/id_rsa
  ```
- Save the file
- Confirm the contents of the file: `cat ~/.ssh/config`

- [x] Check this box when you have successfully completed the previous steps.

### Exercise 6: Clone the repo

- Ensure you are connected to your Pi as your personal user: `whoami`
- Navigate to your home directory: `cd ~`
- Create a new empty directory: `mkdir HD`
- Confirm the directory exists: `ls -l .`
- Clone your csgit repo into the new directory: `git clone git@csgit.stolaf.edu:hd-241/s26/username.git HD`
- You may see a warning about authenticity. Say yes.
- Confirm the clone worked: `ls -al HD/.git`
  There is no code in the directory yet, so we are checking to make sure the git config exists.

NOTE: This new directory on your Pi is now linked to your csgit repo in the cloud. This is how you will submit coding assignments to be graded. If something happens to your Pi, this also serves as a backup so you don't lose your work.

- [x] Check this box when you have successfully completed the previous steps.

## Writing Code (Finally!)

### Exercise 1: Create a Directory

- Ensure you are connected to your Pi as your personal user: `whoami`
- Navigate to your repo for this class: `cd ~/HD`
- Create a directory for this exercise: `mkdir coding-setup`
- Navigate to that directory: `cd coding-setup`
- Confirm you are in the expected directory: `pwd`

- [x] Check this box when you have successfully completed the previous steps.

### Exercise 2: Create Source Code

- Create a new file `hello.c` in this directory. You may use the UI or `touch hello.c`
- Open the file. Copy-paste the following into it:

  ```
  #include <stdio.h>
  int main() {
      printf("Hello, world!\n");
      return 0;
  }
  ```
- Save the file.
- Back in the terminal, confirm that you are in the correct directory: `pwd`
- Confirm that your new file exists: `ls`
- Confirm that your file contains the expected code: `cat hello.c`

- [x] Check this box when you have successfully completed the previous steps.

### Exercise 3: Compile and Run

Still in the terminal.

- Compile your C code into an executable: `gcc hello.c`
- Run your program: `./a.out`
- Confirm the output is as expected: `Hello, world!`

- [x] Check this box when you have successfully completed the previous steps.

### Exercise 4: Ensure Pi Internet Access

In many cases, your computer will automatically share internet access with the Pi via the ethernet connection. To check if this is the case, run:

```
ping yahoo.com
```

If this does not work you can try:

- Configure internet sharing (Mac). See [here](https://raspberrypi-guide.github.io/networking/create-direct-ethernet-connection)
- Connect the Pi to wifi: `sudo raspi-config`
  then `system` -> `wifi`

- [x] Check this box when you have successfully completed the previous steps.

### Exercise 5: Submit Your Work

- Stage your new code for commit: `git add hello.c`
- Commit your code: `git commit -m "hello world"`
- Pull any changes from the cloud to your local repo: `git pull`
- Push your committed code to the cloud: `git push`
- Navigate to [csgit.stolaf.edu](http://csgit.stolaf.edu) and confirm that your work shows up.

NOTE: Git allows multiple people to work on the same repo at the same time. Different people work on different branches to avoid stepping on each others' toes. We don't worry about that in this class since each person has their own repo.

- [x] Check this box when you have successfully completed the previous steps.
