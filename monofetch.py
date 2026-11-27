DEBIAN="""

        ***********
     *******************
   ******          ******
  *****              *****
 *****       ****     ****
*****     *****        ***
 ***      ***          ***
 ***      ***        *****
 ***      ****   ******
 ****       ********
 ****
  *****
   *****
     *****
       ******
         ******
             *****

"""

FEDORA="""

            *************
           **********************
          ***************************
         ********************************
        ************** ********* ********
       ************* *********** ********
      ************* **** * **** *********
     ************* **** ** **** *********
    ************* **** *** **** *********
   ******* *************** **************
  ****** ****************** *************
 ***** **** **** ***** ******************
***** ***** **** ***** ****************
***** **** **** **** ****************
 ******* ********* **************
  ********* *** *************
   **************************


"""

ARCH="""
                  **
                 ****
                ******
               ********
              **********
             ************
            **************
           ****************
          ******************
         ********************
        **********************
       ********       *********
      *********       **********
     **********       ***********
    ***********       ************
   ************       *************
  **                              **

"""

KALI="""

**************
            **********
          **************
**********************
           ***************
      ******            ***********
   ****               *************
 **                  ***           ******
                    ***               ****
                    ****               *****
                    ***
                     ****
                       ***********
                           ***************
                                    *********
                                       ******
                                            **

                                              
"""

GENTOO="""

         *************
     ********************
   *************************
 ***************    ***********
 **************      ***********
***************     **************
 **************    *****************
  *********************************
    ********************************
       ****************************
    ******************************
  ******************************
 ****************************
*************************
*********************
*******************
 ***************
  
"""

RASPBERRY="""

        **                     **
         ***                 ***
         *****             *****
       ********         ********

       ***       ***        ***
     *******   *******    *******
       ***       ***        ***

   ***       ***      ***      ***
 *******   *******  *******  *******
   ***       ***      ***      ***

      ***       ***        ***
    *******   *******    *******
      ***       ***        ***
             
"""

UBUNTU="""

              *********    ********
           ************  ************
        ***************  ************
       *********          **********
         ****                ******  *****
  **********                       *******
 ***********                        ******
*************                        ******
************                         ******
 ***********                        *******
   *******                          ******
       ***                         *******
    ********               *****  ******
      ********           **********  ***
       ***********      ************
          ********       **********
               ***         *****
               
"""

DEEPIN="""

             ************
         ********       *****
      **********       *********
    ***********     **************
   ***********    *****          **
  **  ********   ** ** **         **
 **    *******  ** *** ** **       **
***     ****** ** ***  ** ***       **
**       *****  ****  *** ****      **
**        ****** *   ***  ****      **
***         ***********  *****      **
 **            *****   ******      **
  *****            **********     **
   ************************      **
    **********************     ***
      *******************    ****
        **************    ******
            
"""

NIXOS="""

           ****            ****         ****
             ****           ****       ****
               ****          ****     ****
          **************      ***********
          **************       ****             ****
                                ****           ****
        ****                     ****         ****
       ****                                 **********
**********                                  ***********
**********                                 ****
    ****                                  ****
   ****   ****                           ****
  ****     ****                              
 ****      ******        ************************
          **** ****      ************************
         ****   ****               ****
        ****     ****               ****
       ****       ****               ****
       
"""

PARROT="""

    ****
 *****************
  *****************
   *****************
    *****************
     ***     **************
      **      **************
       *       **************
                **************
                 **************
                 ********  ****
                  *******   ****
                   *******    ***
                    *******    **
                    ********     *
                    ***   ***
                     ***   ***
                      **    
                      
"""

OPENSUSE="""

           ****************
       ************************
   ******  *********          ****
  ************************      ****
 ****************************    ****
************************   ****
******************* ******* ***   ****
******************* ******* ****   ***
*****************  **************  ***
*******************  ***********  ****
 ********************       ****  ***
 ******************************  ****
  **************************   *****
    *****                    ******
     *******              *******
        **********************
            ****************
            
"""

ALPINE="""
        
                  *****
               ***********
            *****************
         ***********************
      *****************************
   ************    *******    ********
************    **   **    **    ********
***********    ****    *  ****    *******
**********    ******    *******     *****
*********    ********    *******     ****
*****************************************
   ***********************************
      *****************************
         ***********************
            *****************
               ***********
                  *****
                  
"""

MINT="""

           ****************
      ****************************
    ********************************
   **********************************
  * ***** ** ***  *****  ***   *******
 ********    **                ********
 ********    **    **    **    ********
*********    **    **    **    *********
*********    **    **    **    *********
*********    **    **    **    *********
 ********    **************    *********
 ********    **************    ********
  ********                    ********
   **********************************
    ********************************
      *****************************
           *****************
           
"""

LINUX="""

        *****
       *******
      ** * * **
       *******
     ***********
   *** ******* ***
  **** ******* ****
  **** ******* ****
  ****************
***** *********** *****
**** ************* ****
  *** ***********  ***

"""

SYSWAY = ("/etc/os-release")
with open(SYSWAY, "r", encoding="utf-8") as f:
    SYSINFO = f.read().rstrip()
def SEARCHID(SYSWAY):
    with open(SYSWAY, 'r', encoding='utf-8') as file:
        for line_number, line in enumerate(file, start=1):
            if line.startswith("ID="):
                return line_number
    return None

def SEARCHFDISTRONAME(SYSWAY):
    with open(SYSWAY, 'r', encoding='utf-8') as file:
        for line_number, line in enumerate(file, start=1):
            if line.startswith("PRETTY_NAME="):
                return line_number
    return None


DISTROIDNUMBER = SEARCHID(SYSWAY)
DISTROIDNUMBER=int(DISTROIDNUMBER)
DISTROIDNUMBER = DISTROIDNUMBER - 1

with open(SYSWAY, 'r', encoding='utf-8') as f:
    LINES = f.readlines()
    LINE = LINES[DISTROIDNUMBER].strip()


FDISTRONUMBER = SEARCHFDISTRONAME(SYSWAY)
FDISTRONUMBER=int(FDISTRONUMBER)
FGISTRONUMBER = FDISTRONUMBER - 1

with open(SYSWAY, 'r', encoding='utf-8') as f:
    FDISTRONAME = f.readlines()
    FDISTRONAMECLEANED = FDISTRONAME[FDISTRONUMBER]
    FDISTRONAMECLEANED = FDISTRONAMECLEANED.replace('"', "")
    FDISTRONAMECLEANED = FDISTRONAMECLEANED.replace("PRETTY_NAME=", "")
    
with open("/proc/sys/kernel/hostname", 'r', encoding='utf-8') as f:
    HOSTNAME = f.readlines
    HOSTNAME=str(HOSTNAME)

SYSINFO = FDISTRONAMECLEANED

def fread(path, mode='r'):
    try:
        f = open(path, mode)
        data = f.read()
        f.close()
        return data
    except:
        return None
environ_data = fread('/proc/self/environ', 'rb')
environ = {}
if environ_data:
    for item in environ_data.split(b'\x00'):
        if item:
            try:
                item_str = item.decode('utf-8')
            except:
                item_str = item.decode('latin-1', errors='ignore')
            if '=' in item_str:
                key, val = item_str.split('=', 1)
                environ[key] = val
DE = None
if 'XDG_CURRENT_DESKTOP' in environ:
    DE = environ['XDG_CURRENT_DESKTOP'].split(':')[0]
elif 'DESKTOP_SESSION' in environ:
    DE = environ['DESKTOP_SESSION']
elif 'GDMSESSION' in environ:
    DE = environ['GDMSESSION']
elif 'XDG_SESSION_DESKTOP' in environ:
    DE = environ['XDG_SESSION_DESKTOP']
    
with open("/proc/self/environ", "r", errors="ignore") as f:
    GPDATA = f.read().split("\x00")
    GP = next((line.split("=")[1] for line in GPDATA if line.startswith("XDG_SESSION_TYPE=")), "Unknown")
    
    DE=str(DE)
    GP=str(GP)

DE="Desktop environment=" + DE
GP="Graphical server=" + GP

try:
    with open('/sys/class/thermal/thermal_zone0/temp', 'r') as f:
        RAWTEMP = f.read().strip()
        TEMPC = int(RAWTEMP) / 1000
        TEMPK = int(TEMPC) + 273.15
        TEMPF = int(TEMPC) * 1.8; TEMPF = int(TEMPF) + 32
        TEMPC = str(TEMPC); TEMPK = str(TEMPK); TEMPF = str(TEMPF)
        TEMP=("TEMPERATURE = °C " + TEMPC + "; °K " + TEMPK + "; °F " + TEMPF)
except FileNotFoundError:
    TEMP=("Can't find temperature")
except PermissionError:
    TEMP=("Can't find temperature")
    
try:
    with open('/sys/class/power_supply/BAT0/capacity', 'r') as f:
        BPRECENT = str(f.read().strip()); BPRECENT = BPRECENT + "%"
except FileNotFoundError:
    BPRECENT=("Unknown")
except PermissionError:
    BPRECENT=("Unknown")
    
try:
    with open('/sys/class/power_supply/BAT0/status', 'r') as f:
        BSTATUS = str(f.read().strip())
except FileNotFoundError:
    BSTATUS=("Unknown")
except PermissionError:
    BSTATUS=("Unknown")
    
BATTERY=(BPRECENT, BSTATUS)
BATTERY=str(BATTERY)
FIX=str.maketrans("", "", "()',")
BATTERY=BATTERY.translate(FIX)
BATTERY=str(BATTERY)
BSTATUS = " (" + BSTATUS + ")"
BATTERY=BPRECENT + BSTATUS
BATTERY="BATTERY = " + BATTERY

RED=("\033[31m")
GREEN=("\033[32m")
YELLOW=("\033[33m")
BLUE=("\033[34m")
MAGENTA=("\033[35m")
CYAN=("\033[36m")
ORANGE=("\033[93m")
RESET = ("\033[0m")

try:
    with open('/etc/rpi-issue'):
        print(RED + RASPBERRY + RESET)
        print(RED + SYSINFO + RESET)
        print(RED + DE + RESET)
        print(RED + GP + RESET)
        print(RED + TEMP + RESET)
        print(RED + BATTERY + RESET)
except FileNotFoundError:
    if LINE == "ID=debian":
        print(RED + DEBIAN + RESET)
        print(RED + SYSINFO + RESET)
        print(RED + DE + RESET)
        print(RED + GP + RESET)
        print(RED + TEMP + RESET)
        print(RED + BATTERY + RESET)
    
    elif LINE == "ID=fedora":
        print(CYAN + FEDORA + RESET)
        print(CYAN + SYSINFO + RESET)
        print(CYAN + DE + RESET)
        print(CYAN + GP + RESET)
        print(CYAN + TEMP + RESET)
        print(CYAN + BATTERY + RESET)
    
    elif LINE == "ID=arch":
        print(BLUE + ARCH + RESET)
        print(BLUE + SYSINFO + RESET)
        print(BLUE + DE + RESET)
        print(BLUE + GP + RESET)
        print(BLUE + TEMP + RESET)
        print(BLUE + BATTERY + RESET)
    
    elif LINE == "ID=kali":
        print(BLUE + KALI + RESET)
        print(BLUE + SYSINFO + RESET)
        print(BLUE + DE + RESET)
        print(BLUE + GP + RESET)
        print(BLUE + TEMP + RESET)
        print(BLUE + BATTERY + RESET)
    
    elif LINE == "ID=gentoo":
        print(MAGENTA + GENTOO + RESET)
        print(MAGENTA + SYSINFO + RESET)
        print(MAGENTA + DE + RESET)
        print(MAGENTA + GP + RESET)
        print(MAGENTA + TEMP + RESET)
        print(MAGENTA + BATTERY + RESET)
        
    elif LINE == "ID=ubuntu":
        print(ORANGE + UBUNTU + RESET)
        print(ORANGE + SYSINFO + RESET)
        print(ORANGE + DE + RESET)
        print(ORANGE + GP + RESET)
        print(ORANGE + TEMP + RESET)
        print(ORANGE + BATTERY + RESET)
        
    elif LINE == "ID=deepin":
        print(CYAN + DEEPIN + RESET)
        print(CYAN + SYSINFO + RESET)
        print(CYAN + DE + RESET)
        print(CYAN + GP + RESET)
        print(CYAN + TEMP + RESET)
        print(CYAN + BATTERY + RESET)
        
    elif LINE == "ID=nixos":
        print(BLUE + NIXOS + RESET)
        print(BLUE + SYSINFO + RESET)
        print(BLUE + DE + RESET)
        print(BLUE + GP + RESET)
        print(BLUE + TEMP + RESET)
        print(BLUE + BATTERY + RESET)
        
    elif LINE == "ID=parrot":
        print(CYAN + PARROT + RESET)
        print(CYAN + SYSINFO + RESET)
        print(CYAN + DE + RESET)
        print(CYAN + GP + RESET)
        print(CYAN + TEMP + RESET)
        print(CYAN + BATTERY + RESET)
        
    elif LINE == "ID=opensuse":
        print(GREEN + OPENSUSE + RESET)
        print(GREEN + SYSINFO + RESET)
        print(GREEN + DE + RESET)
        print(GREEN + GP + RESET)
        print(GREEN + TEMP + RESET)
        print(GREEN + BATTERY + RESET)
        
    elif LINE == "ID=alpine":
        print(BLUE + ALPINE + RESET)
        print(BLUE + SYSINFO + RESET)
        print(BLUE + DE + RESET)
        print(BLUE + GP + RESET)
        print(BLUE + TEMP + RESET)
        print(BLUE + BATTERY + RESET)
        
    elif LINE == "ID=mint":
        print(GREEN + MINT + RESET)
        print(GREEN + SYSINFO + RESET)
        print(GREEN + DE + RESET)
        print(GREEN + GP + RESET)
        print(GREEN + TEMP + RESET)
        print(GREEN + BATTERY + RESET)
    
    else:
        print(YELLOW + LINUX + RESET)
        print(YELLOW + SYSINFO + RESET)
        print(YELLOW + DE + RESET)
        print(YELLOW + GP + RESET)
        print(YELLOW + TEMP + RESET)
        print(YELLOW + BATTERY + RESET)
