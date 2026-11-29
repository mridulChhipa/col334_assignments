Location: LHC
Type: external

$ tracert -d -4 www.iitb.ac.in

Tracing route to www.iitb.ac.in [103.21.124.133]
over a maximum of 30 hops:

  1     4 ms     4 ms     3 ms  10.152.224.3 
  2     4 ms     3 ms     4 ms  10.254.151.9 
  3     5 ms     5 ms     3 ms  10.255.109.100 
  4     5 ms     5 ms     5 ms  10.255.107.3 
  5     8 ms     6 ms     8 ms  10.119.233.65 
  6     9 ms     8 ms     6 ms  10.1.207.69 
  7    11 ms     6 ms     7 ms  10.1.207.122 
  8     8 ms    12 ms     *     10.120.123.118 
  9    65 ms    58 ms    41 ms  10.1.207.121 
 10    57 ms    55 ms    46 ms  10.1.200.137 
 11    44 ms    65 ms    44 ms  10.255.237.94 
 12    46 ms    73 ms    44 ms  10.119.249.49 
 13    44 ms    62 ms    46 ms  10.119.249.50 
 14    46 ms    60 ms    47 ms  10.10.10.1 
 15     *        *        *     Request timed out.
 16     *        *        *     Request timed out.
 17     *        *        *     Request timed out.
 18     *        *        *     Request timed out.
 19     *        *        *     Request timed out.
 20     *        *        *     Request timed out.
 21     *        *        *     Request timed out.
 22     *        *        *     Request timed out.
 23     *        *        *     Request timed out.
 24     *        *        *     Request timed out.
 25     *        *        *     Request timed out.
 26     *        *        *     Request timed out.
 27     *        *        *     Request timed out.
 28     *        *        *     Request timed out.
 29     *        *        *     Request timed out.
 30     *        *        *     Request timed out.

Trace complete.

$ tracert -d -4 www.mit.edu

Tracing route to e9566.dscb.akamaiedge.net [23.9.117.229]
over a maximum of 30 hops:

  1     6 ms    50 ms    42 ms  10.152.224.3 
  2     6 ms     6 ms     3 ms  10.254.151.9 
  3     7 ms    15 ms     5 ms  10.255.109.100 
  4     5 ms     4 ms     4 ms  10.255.107.3 
  5     5 ms     5 ms     5 ms  10.119.233.65 
  6     *        *        *     Request timed out.
  7    10 ms     7 ms     7 ms  10.119.234.162 
  8    23 ms    11 ms     8 ms  59.144.234.93 
  9    45 ms    48 ms    46 ms  116.119.35.162 
 10    53 ms    67 ms    44 ms  23.65.124.252 
 11    41 ms    43 ms    43 ms  23.9.117.229 

Trace complete.

$ tracert -d -4 8.8.8.8

Tracing route to 8.8.8.8 over a maximum of 30 hops

  1    34 ms    47 ms    52 ms  10.152.224.3 
  2     3 ms     3 ms     2 ms  10.254.151.13 
  3     4 ms    19 ms     4 ms  10.255.109.100 
  4     5 ms     6 ms     9 ms  10.255.107.3 
  5    31 ms     7 ms    19 ms  10.119.233.65 
  6    43 ms    46 ms    47 ms  10.1.207.69 
  7    84 ms    43 ms    46 ms  10.1.200.137 
  8    40 ms    41 ms    40 ms  10.255.238.122 
  9    39 ms    40 ms    41 ms  10.152.7.214 
 10    41 ms    41 ms    44 ms  72.14.204.62 
 11    50 ms    42 ms    43 ms  72.14.239.103 
 12    41 ms    41 ms    41 ms  142.250.61.203 
 13    42 ms    41 ms    43 ms  8.8.8.8 

Trace complete.

$ tracert -d -4 1.1.1.1

Tracing route to 1.1.1.1 over a maximum of 30 hops

  1    38 ms    50 ms    52 ms  10.152.224.3 
  2     4 ms     4 ms     3 ms  10.254.151.9 
  3    19 ms     6 ms     5 ms  10.255.109.100 
  4     5 ms    16 ms     4 ms  10.255.107.3 
  5     5 ms     5 ms     4 ms  10.119.233.65 
  6     *        *        *     Request timed out.
  7     *        *        *     Request timed out.
  8     *        *        *     Request timed out.
  9     *        *        *     Request timed out.
 10     9 ms    16 ms    27 ms  100.99.0.210 
 11    33 ms     6 ms     6 ms  1.1.1.1 

Trace complete.

$ tracert -d -4 www.google.com

Tracing route to www.google.com [142.251.155.119]
over a maximum of 30 hops:

  1     4 ms     3 ms     2 ms  10.152.224.3 
  2     5 ms     5 ms     4 ms  10.254.151.13 
  3     4 ms     4 ms     4 ms  10.255.109.100 
  4     7 ms    17 ms    16 ms  10.255.107.3 
  5     8 ms     6 ms    20 ms  10.119.233.65 
  6    42 ms    43 ms    43 ms  10.1.207.69 
  7    44 ms    44 ms    48 ms  10.1.200.137 
  8    40 ms    40 ms    44 ms  10.255.238.122 
  9    43 ms    41 ms    54 ms  10.152.7.214 
 10    44 ms    47 ms    43 ms  142.251.155.119 

Trace complete.

$ tracert -d -4 www.amazon.com

Tracing route to cf.47cf2c8c9-frontier.amazon.com [108.158.1.231]
over a maximum of 30 hops:

  1    15 ms     8 ms    46 ms  10.152.224.3 
  2    23 ms     7 ms     8 ms  10.254.151.13 
  3    26 ms    45 ms     6 ms  10.255.109.100 
  4     6 ms     5 ms     4 ms  10.255.107.3 
  5     5 ms     5 ms     4 ms  10.119.233.65 
  6     *        *        *     Request timed out.
  7     6 ms     6 ms     6 ms  10.119.234.162 
  8     7 ms     7 ms     7 ms  59.144.234.93 
  9     *        *        *     Request timed out.
 10     *        *        *     Request timed out.
 11     *        *        *     Request timed out.
 12     *        *        *     Request timed out.
 13     *        *        *     Request timed out.
 14    82 ms    85 ms    80 ms  108.158.1.231 

Trace complete.

$ tracert -d -4 codeforces.com

Tracing route to codeforces.com [104.26.6.164]
over a maximum of 30 hops:

  1     4 ms     7 ms    47 ms  10.152.224.3 
  2    10 ms     8 ms     4 ms  10.254.151.9 
  3     4 ms    26 ms    17 ms  10.255.109.100 
  4     5 ms     9 ms     4 ms  10.255.107.3 
  5    21 ms     6 ms     5 ms  10.119.233.65 
  6     *        *        *     Request timed out.
  7    10 ms    11 ms     9 ms  10.119.234.162 
  8     *        *        *     Request timed out.
  9     *        *        *     Request timed out.
 10    12 ms     *        9 ms  121.240.255.30 
 11     *        *        *     Request timed out.
 12     7 ms     7 ms     8 ms  104.26.6.164 

Trace complete.

$ tracert -d -4 www.codechef.com

Tracing route to www.codechef.com [104.26.5.157]
over a maximum of 30 hops:

  1    47 ms    43 ms    49 ms  10.152.224.3 
  2    14 ms     5 ms     3 ms  10.254.151.13 
  3     6 ms    10 ms     5 ms  10.255.109.100 
  4     8 ms    11 ms     7 ms  10.255.107.3 
  5     7 ms     5 ms     5 ms  10.119.233.65 
  6     *        *        *     Request timed out.
  7     8 ms    22 ms     6 ms  10.119.234.162 
  8     8 ms     6 ms     *     14.143.159.145 
  9     *        *        *     Request timed out.
 10     *        *       13 ms  121.240.255.30 
 11     7 ms     7 ms    24 ms  104.23.231.30 
 12     7 ms     6 ms     7 ms  104.26.5.157 

Trace complete.

$ tracert -d -4 leetcode.com

Tracing route to leetcode.com [104.20.41.79]
over a maximum of 30 hops:

  1     8 ms    48 ms    51 ms  10.152.224.3 
  2     4 ms     8 ms     4 ms  10.254.151.9 
  3     4 ms     3 ms     3 ms  10.255.109.100 
  4     6 ms     5 ms     4 ms  10.255.107.3 
  5     5 ms     5 ms     6 ms  10.119.233.65 
  6     *        *        *     Request timed out.
  7     7 ms    11 ms     9 ms  10.119.234.162 
  8     *        7 ms    20 ms  14.143.159.145 
  9     *        *        *     Request timed out.
 10     *        *        8 ms  121.240.255.30 
 11     *        *        *     Request timed out.
 12     8 ms     9 ms     7 ms  104.20.41.79 

Trace complete.

$ tracert -d -4 www.jnu.ac.in

Tracing route to jnu.ac.in [202.41.10.26]
over a maximum of 30 hops:

  1    29 ms    37 ms    49 ms  10.152.224.3 
  2     3 ms     3 ms     3 ms  10.254.151.9 
  3     4 ms     5 ms     4 ms  10.255.109.100 
  4     5 ms     6 ms     5 ms  10.255.107.3 
  5     5 ms     5 ms     6 ms  10.119.233.65 
  6    21 ms     7 ms     8 ms  10.1.207.69 
  7    21 ms    28 ms     7 ms  10.119.230.61 
  8     8 ms     9 ms     9 ms  10.119.230.62 
  9     *        *        *     Request timed out.
 10     *        *        *     Request timed out.
 11     *        *        *     Request timed out.
 12     *        *        *     Request timed out.
 13     *        *        *     Request timed out.
 14     *        *        *     Request timed out.
 15     *        *        *     Request timed out.
 16     *        *        *     Request timed out.
 17     *        *        *     Request timed out.
 18     *        *        *     Request timed out.
 19     *        *        *     Request timed out.
 20     *        *        *     Request timed out.
 21     *        *        *     Request timed out.
 22     *        *        *     Request timed out.
 23     *        *        *     Request timed out.
 24     *        *        *     Request timed out.
 25     *        *        *     Request timed out.
 26     *        *        *     Request timed out.
 27     *        *        *     Request timed out.
 28     *        *        *     Request timed out.
 29     *        *        *     Request timed out.
 30     *        *        *     Request timed out.

Trace complete.

$ tracert -d -4 www.isid.ac.in

Tracing route to www.isid.ac.in [14.139.226.61]
over a maximum of 30 hops:

  1    37 ms    52 ms    49 ms  10.152.224.3 
  2    10 ms     7 ms     5 ms  10.254.151.13 
  3     4 ms     6 ms     5 ms  10.255.109.100 
  4     5 ms     4 ms     4 ms  10.255.107.3 
  5     7 ms     5 ms     5 ms  10.119.233.65 
  6     *        *        *     Request timed out.
  7     7 ms    13 ms     8 ms  14.139.226.50 
  8     *        *        *     Request timed out.
  9     *        *        *     Request timed out.
 10     *        *        *     Request timed out.
 11     *        *        *     Request timed out.
 12     *        *        *     Request timed out.
 13     *        *        *     Request timed out.
 14     *        *        *     Request timed out.
 15     *        *        *     Request timed out.
 16     *        *        *     Request timed out.
 17     *        *        *     Request timed out.
 18     *        *        *     Request timed out.
 19     *        *        *     Request timed out.
 20     *        *        *     Request timed out.
 21     *        *        *     Request timed out.
 22     *        *        *     Request timed out.
 23     *        *        *     Request timed out.
 24     *        *        *     Request timed out.
 25     *        *        *     Request timed out.
 26     *        *        *     Request timed out.
 27     *        *        *     Request timed out.
 28     *        *        *     Request timed out.
 29     *        *        *     Request timed out.
 30     *        *        *     Request timed out.

Trace complete.

$ tracert -d -4 www.aiims.edu

Tracing route to www.aiims.edu [203.115.96.82]
over a maximum of 30 hops:

  1     5 ms    17 ms     7 ms  10.152.224.3 
  2     3 ms     5 ms     4 ms  10.254.151.13 
  3     4 ms     5 ms     5 ms  10.255.109.100 
  4     5 ms     4 ms     4 ms  10.255.107.3 
  5     5 ms     5 ms     6 ms  10.119.233.65 
  6     *        *        *     Request timed out.
  7     6 ms     6 ms     6 ms  10.119.234.162 
  8     7 ms     7 ms     7 ms  59.144.234.93 
  9     9 ms     9 ms     9 ms  202.56.234.206 
 10     9 ms    10 ms     9 ms  203.115.98.6 
 11    10 ms    10 ms    12 ms  203.115.96.217 
 12    36 ms     9 ms     9 ms  203.115.96.130 
 13    12 ms    12 ms    17 ms  203.115.96.82 

Trace complete.

$ tracert -d -4 www.nta.ac.in

Tracing route to www.nta.ac.in [20.219.187.119]
over a maximum of 30 hops:

  1    25 ms     3 ms     2 ms  10.152.224.3 
  2     8 ms     6 ms     4 ms  10.254.151.9 
  3     6 ms     6 ms     7 ms  10.255.109.100 
  4    30 ms    32 ms    16 ms  10.255.107.3 
  5     5 ms     4 ms     5 ms  10.119.233.65 
  6     *        *        *     Request timed out.
  7    13 ms     6 ms     6 ms  10.119.234.162 
  8     8 ms     6 ms     8 ms  104.44.13.22 
  9    32 ms    31 ms     *     104.44.51.53 
 10     *       36 ms     *     104.44.53.121 
 11    33 ms     *        *     104.44.31.58 
 12     *        *        *     Request timed out.
 13     *        *        *     Request timed out.
 14     *        *        *     Request timed out.
 15     *        *        *     Request timed out.
 16     *        *        *     Request timed out.
 17     *        *        *     Request timed out.
 18     *        *        *     Request timed out.
 19     *        *        *     Request timed out.
 20     *        *        *     Request timed out.
 21     *        *        *     Request timed out.
 22     *        *        *     Request timed out.
 23     *        *        *     Request timed out.
 24     *        *        *     Request timed out.
 25     *        *        *     Request timed out.
 26     *        *        *     Request timed out.
 27     *        *        *     Request timed out.
 28     *        *        *     Request timed out.
 29     *        *        *     Request timed out.
 30     *        *        *     Request timed out.

Trace complete.

$ tracert -d -4 ncert.nic.in

Tracing route to ncert.nic.in [164.100.166.133]
over a maximum of 30 hops:

  1     3 ms     3 ms     3 ms  10.152.224.3 
  2     4 ms     4 ms     3 ms  10.254.151.9 
  3     6 ms    10 ms     7 ms  10.255.109.100 
  4     5 ms     6 ms     5 ms  10.255.107.3 
  5     5 ms     6 ms     6 ms  10.119.233.65 
  6     *        *        *     Request timed out.
  7     *        *        *     Request timed out.
  8     *        *        *     Request timed out.
  9     *        *        *     Request timed out.
 10     *        *        *     Request timed out.
 11     *        *        *     Request timed out.
 12     *        *        *     Request timed out.
 13     *        *        *     Request timed out.
 14     *        *        *     Request timed out.
 15     *        *        *     Request timed out.
 16     *        *        *     Request timed out.
 17     *        *        *     Request timed out.
 18     *        *        *     Request timed out.
 19     *        *        *     Request timed out.
 20     *        *        *     Request timed out.
 21     *        *        *     Request timed out.
 22     *        *        *     Request timed out.
 23     *        *        *     Request timed out.
 24     *        *        *     Request timed out.
 25     *        *        *     Request timed out.
 26     *        *        *     Request timed out.
 27     *        *        *     Request timed out.
 28     *        *        *     Request timed out.
 29     *        *        *     Request timed out.
 30     *        *        *     Request timed out.

Trace complete.

$ tracert -d -4 www.iisc.ac.in

Tracing route to www.iisc.ac.in [4.247.151.127]
over a maximum of 30 hops:

  1     4 ms    17 ms     4 ms  10.152.224.3 
  2     4 ms     3 ms     3 ms  10.254.151.13 
  3     9 ms     5 ms     6 ms  10.255.109.100 
  4     6 ms     5 ms     4 ms  10.255.107.3 
  5     5 ms     4 ms     5 ms  10.119.233.65 
  6     *        *        *     Request timed out.
  7    27 ms     7 ms     8 ms  10.119.234.162 
  8    12 ms    14 ms     7 ms  104.44.13.22 
  9    32 ms     *       36 ms  104.44.51.53 
 10    35 ms     *        *     104.44.53.121 
 11     *       33 ms     *     104.44.31.58 
 12     *        *        *     Request timed out.
 13     *        *        *     Request timed out.
 14     *        *        *     Request timed out.
 15     *        *        *     Request timed out.
 16     *        *        *     Request timed out.
 17    35 ms    33 ms    33 ms  4.247.151.127 

Trace complete.

$ tracert -d -4 www.cmi.ac.in

Tracing route to webserver.cmi.ac.in [203.197.244.7]
over a maximum of 30 hops:

  1     5 ms     7 ms     4 ms  10.152.224.3 
  2     5 ms     5 ms     6 ms  10.254.151.13 
  3     6 ms     4 ms     5 ms  10.255.109.100 
  4     6 ms     9 ms     4 ms  10.255.107.3 
  5     5 ms    24 ms     5 ms  10.119.233.65 
  6     *        *        *     Request timed out.
  7    13 ms    27 ms     7 ms  10.119.234.162 
  8     *       10 ms     6 ms  14.143.159.145 
  9     *        *        *     Request timed out.
 10    59 ms    60 ms    67 ms  203.197.244.7 

Trace complete.

