 
$ tracert -d -4 www.iitb.ac.in

Tracing route to www.iitb.ac.in [103.21.124.133]
over a maximum of 30 hops:

  1     5 ms     2 ms     1 ms  10.184.0.13 
  2    28 ms     5 ms     7 ms  10.255.109.100 
  3    13 ms    12 ms     *     10.255.107.3 
  4     8 ms     9 ms     8 ms  10.119.233.65 
  5     9 ms     7 ms     8 ms  10.1.207.69 
  6    11 ms     9 ms    10 ms  10.1.207.122 
  7    16 ms    10 ms     7 ms  10.120.123.118 
  8    34 ms    48 ms    46 ms  10.1.207.121 
  9    39 ms    38 ms    36 ms  10.1.200.137 
 10    38 ms    36 ms    37 ms  10.255.238.122 
 11    38 ms    28 ms    29 ms  10.119.249.49 
 12    36 ms    37 ms    36 ms  10.119.249.50 
 13    29 ms    33 ms    31 ms  10.10.10.1 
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

$ tracert -d -4 www.mit.edu

Tracing route to e9566.dscb.akamaiedge.net [118.215.155.66]
over a maximum of 30 hops:

  1     5 ms     4 ms     9 ms  10.184.0.13 
  2     5 ms     9 ms    15 ms  10.255.109.100 
  3     8 ms    11 ms     7 ms  10.255.107.3 
  4     *        5 ms     9 ms  10.119.233.65 
  5     *        *        *     Request timed out.
  6    10 ms    16 ms    12 ms  10.119.234.162 
  7    10 ms    10 ms     8 ms  136.232.148.177 
  8     *        *        *     Request timed out.
  9     *        *        *     Request timed out.
 10    13 ms    15 ms     *     49.44.117.1 
 11    22 ms    15 ms    15 ms  118.215.155.66 

Trace complete.

$ tracert -d -4 8.8.8.8

Tracing route to 8.8.8.8 over a maximum of 30 hops

  1     9 ms    11 ms     6 ms  10.184.0.13 
  2     9 ms     8 ms     6 ms  10.255.109.100 
  3     9 ms    13 ms     7 ms  10.255.107.3 
  4    13 ms    12 ms     6 ms  10.119.233.65 
  5    61 ms    36 ms    40 ms  10.1.207.69 
  6    31 ms    34 ms    31 ms  10.1.200.137 
  7    30 ms    41 ms    49 ms  10.255.237.94 
  8    40 ms    36 ms    36 ms  10.152.7.214 
  9    39 ms    96 ms    37 ms  72.14.204.62 
 10    32 ms    31 ms    32 ms  142.251.49.177 
 11    38 ms    39 ms    39 ms  142.250.227.71 
 12    39 ms    38 ms    40 ms  8.8.8.8 

Trace complete.

$ tracert -d -4 www.google.com

Tracing route to www.google.com [142.251.151.119]
over a maximum of 30 hops:

  1     7 ms    11 ms     5 ms  10.184.0.13 
  2     6 ms     7 ms     6 ms  10.255.109.100 
  3     4 ms     4 ms     6 ms  10.255.107.3 
  4     8 ms    11 ms     7 ms  10.119.233.65 
  5    48 ms    32 ms    36 ms  10.1.207.69 
  6   238 ms    35 ms    36 ms  10.1.200.137 
  7    41 ms    38 ms    42 ms  10.255.237.94 
  8    64 ms    43 ms    44 ms  10.152.7.214 
  9    47 ms    45 ms    46 ms  142.251.151.119 

Trace complete.

$ tracert -d -4 www.iisc.ac.in

Tracing route to www.iisc.ac.in [4.247.151.127]
over a maximum of 30 hops:

  1    10 ms     7 ms     5 ms  10.184.0.13 
  2     8 ms     9 ms     7 ms  10.255.109.100 
  3    13 ms     7 ms     6 ms  10.255.107.3 
  4     6 ms     4 ms     8 ms  10.119.233.65 
  5     *        *        *     Request timed out.
  6    12 ms     9 ms    13 ms  10.119.234.162 
  7    12 ms    12 ms    13 ms  104.44.13.22 
  8    33 ms    32 ms     *     104.44.51.53 
  9    37 ms     *       71 ms  104.44.53.127 
 10     *        *        *     Request timed out.
 11     *        *        *     Request timed out.
 12     *        *        *     Request timed out.
 13     *        *        *     Request timed out.
 14     *        *        *     Request timed out.
 15    35 ms    34 ms    35 ms  104.44.20.42 
 16     *        *        *     Request timed out.
 17     *        *        *     Request timed out.
 18     *        *        *     Request timed out.
 19     *        *        *     Request timed out.
 20    35 ms    34 ms    36 ms  4.247.151.127 

Trace complete.

$ tracert -d -4 www.iitg.ac.in

Tracing route to www.iitg.ac.in [14.139.196.75]
over a maximum of 30 hops:

  1    15 ms     8 ms    15 ms  10.184.0.13 
  2     6 ms     4 ms     5 ms  10.255.109.100 
  3     8 ms    10 ms    14 ms  10.255.107.3 
  4    12 ms    10 ms     6 ms  10.119.233.65 
  5    34 ms    38 ms    35 ms  10.1.207.69 
  6    42 ms    43 ms    40 ms  10.1.200.137 
  7    50 ms    49 ms    53 ms  10.255.237.26 
  8    45 ms    42 ms    45 ms  10.255.239.14 
  9    45 ms    45 ms    45 ms  10.119.254.241 
 10    45 ms    45 ms    46 ms  10.119.254.242 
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

$ tracert -d -4 www.cmi.ac.in

Tracing route to webserver.cmi.ac.in [123.63.203.217]
over a maximum of 30 hops:

  1    10 ms   174 ms     3 ms  10.184.0.13 
  2    17 ms     7 ms     *     10.255.109.100 
  3    18 ms   135 ms     6 ms  10.255.107.3 
  4     7 ms     7 ms     7 ms  10.119.233.65 
  5     *        *        *     Request timed out.
  6     8 ms     7 ms     8 ms  10.119.234.162 
  7     9 ms    14 ms    13 ms  14.143.159.145 
  8     *        *        *     Request timed out.
  9    16 ms    10 ms    16 ms  14.143.254.242 
 10     *        *        *     Request timed out.
 11    50 ms    53 ms    47 ms  123.63.203.217 

Trace complete.


Tracing route to jnu.ac.in [202.41.10.26]
over a maximum of 30 hops:

  1    10 ms    11 ms     6 ms  10.184.0.13 
  2     4 ms     3 ms     4 ms  10.255.109.100 
  3     5 ms     5 ms     5 ms  10.255.107.3 
  4     4 ms     4 ms     5 ms  10.119.233.65 
  5    10 ms     8 ms    24 ms  10.1.207.69 
  6     6 ms    11 ms     6 ms  10.119.230.61 
  7     7 ms     7 ms    15 ms  10.119.230.62 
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
