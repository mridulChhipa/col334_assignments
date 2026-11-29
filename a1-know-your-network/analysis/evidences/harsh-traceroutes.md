```
`Microsoft Windows [Version 10.0.26200.9168]
(c) Microsoft Corporation. All rights reserved.

D:\HARSH_TRANSFER\CLASS MATERIAL\SEM 5\COL 334\Assignment1>whoami
harsh-vivobook\harsh verma

D:\HARSH_TRANSFER\CLASS MATERIAL\SEM 5\COL 334\Assignment1> ipconfig /all

Windows IP Configuration

   Host Name . . . . . . . . . . . . : HARSH-VIVOBOOK
   Primary Dns Suffix  . . . . . . . : 
   Node Type . . . . . . . . . . . . : Hybrid
   IP Routing Enabled. . . . . . . . : No
   WINS Proxy Enabled. . . . . . . . : No

Unknown adapter Local Area Connection:

   Media State . . . . . . . . . . . : Media disconnected
   Connection-specific DNS Suffix  . : 
   Description . . . . . . . . . . . : TAP-Windows Adapter V9 for OpenVPN Connect
   Physical Address. . . . . . . . . : 00-FF-82-28-8E-A4
   DHCP Enabled. . . . . . . . . . . : No
   Autoconfiguration Enabled . . . . : Yes

Unknown adapter OpenVPN Connect DCO Adapter:

   Media State . . . . . . . . . . . : Media disconnected
   Connection-specific DNS Suffix  . :
   Description . . . . . . . . . . . : OpenVPN Data Channel Offload
   Physical Address. . . . . . . . . :
   DHCP Enabled. . . . . . . . . . . : No
   Autoconfiguration Enabled . . . . : Yes

Wireless LAN adapter Local Area Connection* 1:

   Media State . . . . . . . . . . . : Media disconnected
   Connection-specific DNS Suffix  . :
   Description . . . . . . . . . . . : Microsoft Wi-Fi Direct Virtual Adapter
   Physical Address. . . . . . . . . : DA-B3-2F-A7-02-F3
   DHCP Enabled. . . . . . . . . . . : Yes
   Autoconfiguration Enabled . . . . : Yes

Wireless LAN adapter Local Area Connection* 2:

   Media State . . . . . . . . . . . : Media disconnected
   Connection-specific DNS Suffix  . :
   Description . . . . . . . . . . . : Microsoft Wi-Fi Direct Virtual Adapter #2
   Physical Address. . . . . . . . . : DE-B3-2F-A7-02-F3
   DHCP Enabled. . . . . . . . . . . : Yes
   Autoconfiguration Enabled . . . . : Yes

Wireless LAN adapter Wi-Fi:

   Connection-specific DNS Suffix  . : iitd.ac.in
   Description . . . . . . . . . . . : Realtek 8852BE Wireless LAN WiFi 6 PCI-E NIC
   Physical Address. . . . . . . . . : D8-B3-2F-A7-02-F3
   DHCP Enabled. . . . . . . . . . . : Yes
   Autoconfiguration Enabled . . . . : Yes
   IPv6 Address. . . . . . . . . . . : 2001:df4:e000:3fd2:3b26:4895:c869:5ecd(Preferred)
   Temporary IPv6 Address. . . . . . : 2001:df4:e000:3fd2:d818:e3cf:47bb:8d9d(Preferred)
   Link-local IPv6 Address . . . . . : fe80::c3ea:5c0f:d690:bd42%8(Preferred)
   IPv4 Address. . . . . . . . . . . : 10.184.17.169(Preferred) 
   Subnet Mask . . . . . . . . . . . : 255.255.224.0
   Lease Obtained. . . . . . . . . . : 18 August 2026 20:55:31
   Lease Expires . . . . . . . . . . : 18 August 2026 23:55:35
   Default Gateway . . . . . . . . . : fe80::255:242:1%8
                                       10.184.0.1
   DHCP Server . . . . . . . . . . . : 10.7.172.209
   DHCPv6 IAID . . . . . . . . . . . : 131642159
   DHCPv6 Client DUID. . . . . . . . : 00-01-00-01-2F-87-60-2E-00-4C-E1-86-E4-A5
   DNS Servers . . . . . . . . . . . : 2001:df4:e000:26::202
                                       2001:df4:e000:29::104
                                       2001:df4:e000:29::105
                                       10.7.172.202
                                       10.10.1.4
                                       10.10.1.5
                                       10.10.2.2
   NetBIOS over Tcpip. . . . . . . . : Enabled

Ethernet adapter vEthernet (WSL (Hyper-V firewall)):

   Connection-specific DNS Suffix  . :
   Description . . . . . . . . . . . : Hyper-V Virtual Ethernet Adapter
   Physical Address. . . . . . . . . : 00-15-5D-72-C1-7A
   DHCP Enabled. . . . . . . . . . . : No
   Autoconfiguration Enabled . . . . : Yes
   Link-local IPv6 Address . . . . . : fe80::923:50e9:c108:bf3%54(Preferred)
   IPv4 Address. . . . . . . . . . . : 172.29.80.1(Preferred)
   Subnet Mask . . . . . . . . . . . : 255.255.240.0
   Default Gateway . . . . . . . . . :
   DHCPv6 IAID . . . . . . . . . . . : 905975133
   DHCPv6 Client DUID. . . . . . . . : 00-01-00-01-2F-87-60-2E-00-4C-E1-86-E4-A5
   NetBIOS over Tcpip. . . . . . . . : Enabled

D:\HARSH_TRANSFER\CLASS MATERIAL\SEM 5\COL 334\Assignment1>tracert -d -4 www.codechef.com

Tracing route to www.codechef.com [172.67.75.52]
over a maximum of 30 hops:

  1     3 ms     2 ms     4 ms  10.184.0.13 
  2     4 ms     7 ms     5 ms  10.255.109.100 
  3     4 ms     3 ms     4 ms  10.255.107.3 
  4     6 ms     8 ms     *     10.119.233.65 
  5     *        *        *     Request timed out.
  6     7 ms     6 ms     5 ms  10.119.234.162 
  7     7 ms     9 ms     7 ms  14.143.159.145 
  8     *        *        *     Request timed out.
  9     *        *        *     Request timed out.
 10     7 ms     7 ms     8 ms  104.23.231.30 
 11     8 ms     6 ms     7 ms  172.67.75.52 

Trace complete.

D:\HARSH_TRANSFER\CLASS MATERIAL\SEM 5\COL 334\Assignment1> tarcert -d -4 codeforces.com
'tarcert' is not recognized as an internal or external command,
operable program or batch file.

D:\HARSH_TRANSFER\CLASS MATERIAL\SEM 5\COL 334\Assignment1>tracert -d -4 codeforces.com

Tracing route to codeforces.com [104.26.6.164]
over a maximum of 30 hops:

  1     6 ms     6 ms     9 ms  10.184.0.13 
  2     7 ms     8 ms     8 ms  10.255.109.100 
  3     6 ms    10 ms     5 ms  10.255.107.3 
  4     7 ms     6 ms     7 ms  10.119.233.65 
  5     *        *        *     Request timed out.
  6    28 ms    18 ms    11 ms  10.119.234.162 
  7    80 ms    27 ms    80 ms  14.143.159.145 
  8     *        *        *     Request timed out.
  9     7 ms     *       14 ms  121.240.255.30 
 10     *        8 ms     *     104.23.231.7 
 11     6 ms     6 ms     7 ms  104.26.6.164 

Trace complete.

D:\HARSH_TRANSFER\CLASS MATERIAL\SEM 5\COL 334\Assignment1>tracert -d -4 www.amazon.com

Tracing route to e15316.dsca.akamaiedge.net [23.2.78.137]
over a maximum of 30 hops:

  1     3 ms     5 ms     3 ms  10.184.0.13 
  2     4 ms     4 ms     4 ms  10.255.109.100 
  3     3 ms     4 ms     4 ms  10.255.107.3 
  4     5 ms     5 ms     5 ms  10.119.233.65 
  6     7 ms     7 ms     7 ms  10.119.234.162
  7     7 ms    11 ms     7 ms  59.144.234.93
  8    64 ms    75 ms    64 ms  116.119.35.162
  9   108 ms    73 ms    90 ms  23.65.124.252
 10    73 ms     *       67 ms  23.2.78.137

Trace complete.

D:\HARSH_TRANSFER\CLASS MATERIAL\SEM 5\COL 334\Assignment1>tracert -d -4 www.amazon.in

Tracing route to cf.c95e7e602-frontier.amazon.in [13.225.95.181]
over a maximum of 30 hops:

  1     3 ms     3 ms     3 ms  10.184.0.13
  2     6 ms     6 ms     6 ms  10.255.109.100
  3     5 ms    35 ms     4 ms  10.255.107.3
  4     6 ms     9 ms     6 ms  10.119.233.65
  5     *        *        *     Request timed out.
  6    32 ms     7 ms    15 ms  10.119.234.162
  7    39 ms     9 ms     9 ms  136.232.148.177
  8     *        *        *     Request timed out.
  9     *        *        *     Request timed out.
 10     *        *        *     Request timed out.
 11     *        *        *     Request timed out.
 12     *        *        *     Request timed out.
 13     *        *        *     Request timed out.
 14    43 ms     9 ms    12 ms  13.225.95.181

Trace complete.

D:\HARSH_TRANSFER\CLASS MATERIAL\SEM 5\COL 334\Assignment1>tracert -d -4 leetcode.com

Tracing route to leetcode.com [172.66.154.160]
over a maximum of 30 hops:

  1     5 ms     3 ms     4 ms  10.184.0.13 
  2     8 ms    11 ms     4 ms  10.255.109.100 
  3     6 ms     5 ms     7 ms  10.255.107.3 
  4   207 ms     5 ms     8 ms  10.119.233.65 
  5     *        *        *     Request timed out.
  6    34 ms   105 ms     7 ms  10.119.234.162 
  7    40 ms    11 ms   185 ms  14.143.159.145 
  8     *        *        *     Request timed out.
  9    32 ms    10 ms     *     121.240.255.30 
 10     9 ms     *       70 ms  104.23.231.11 
 11    10 ms    12 ms    13 ms  172.66.154.160 

Trace complete.

D:\HARSH_TRANSFER\CLASS MATERIAL\SEM 5\COL 334\Assignment1>
```

