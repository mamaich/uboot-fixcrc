# uboot-fixcrc
Fix CRC in modified u-boot environment

Usage:  
python fixcrc_uboot_env.py env.bin  

env.bin should be 65536 bytes or less.  
File would be padded with zeroes if less than 65536 bytes.
