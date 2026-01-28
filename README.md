# PCAP to CSV Feature Extractor using PyShark



**Author:** Leo Martinez III – [LinkedIn](https://www.linkedin.com/in/leo-martinez-iii/)



**Contact:** [leo.martinez@students.tamuk.edu](mailto:leo.martinez@students.tamuk.edu)



**Created:** Fall 2025



To clone this repository:



```bash

git clone https://github.com/LeoMartinezTAMUK/pcap-to-csv-extractor.git

```



---



This project implements a Python-based PCAP feature extraction tool using **PyShark**. The program processes a packet capture (PCAP) file and converts packet-level network data into a structured CSV format suitable for traffic analysis, cybersecurity research, and machine learning workflows.



The extractor safely handles multiple protocols and gracefully manages packets that lack certain fields (e.g., non-IP or non-TCP packets).



---



## Key Features:



- **Language**: Python 3

- **IDE**: Spyder (or any Python-compatible IDE)

- **Libraries Used**:

&nbsp; - `pyshark`

&nbsp; - `csv` (Python standard library)



---



## PCAP File:



The input for this project is a `.pcap` file containing captured network traffic. The PCAP may include a mix of TCP, UDP, and non-IP packets. Packets lacking certain protocol layers are still processed, with missing fields marked as `N/A` in the output.



---



## Extracted Features:



Each packet is converted into a single row in the output CSV file with the following fields:



- Packet Number

- Timestamp

- Source IP Address

- Destination IP Address

- Highest Protocol Layer

- Packet Length

- Packet Info (if available)

- Source Port

- Destination Port

- TCP Flags

- Time-To-Live (TTL)

- TCP Sequence Number

- TCP Acknowledgment Number



---



## Implementation Details:



- **PCAP Parsing**: The `pyshark.FileCapture()` method is used to iterate through packets lazily, allowing large PCAP files to be processed efficiently.

- **Defensive Field Extraction**: Protocol fields are accessed only after verifying their existence to prevent runtime errors when encountering malformed or unsupported packets.

- **Transport-Layer Handling**: Source and destination ports are dynamically extracted for both TCP and UDP packets using PyShark’s `transport\_layer` attribute.

- **TCP-Specific Features**: TCP flags, sequence numbers, and acknowledgment numbers are extracted when applicable.

- **Error Handling**: Packet-level exceptions are caught and logged, allowing processing to continue uninterrupted.



---



## Output:



The output is a CSV file (`output.csv`) containing structured packet-level data. This format is well-suited for:



- Network traffic analysis

- Intrusion detection research

- Dataset creation for machine learning models

- Statistical or behavioral analysis using tools such as Pandas or Excel



---



## Running the Program:



1. Ensure **Wireshark / tshark** is installed and accessible from your system path.

2. Install the required Python library:

```bash

pip install pyshark

```

3. Place your PCAP file in the project directory.

4. Update the input filename in the script:

```bash

cap = pyshark.FileCapture('example.pcap')

```

5. Run the script:

```bash

python pcap\_to\_csv.py

```



---



## Notes:



- PyShark prioritizes readability and correctness over raw performance; extremely large PCAP files may take longer to process.

- Non-IP or unsupported packets are included in the output with `N/A` values for unavailable fields.

- This project serves as a foundational tool and can be extended to include flow-based features such as packet inter-arrival time or session duration.



---



## Repository Structure:



Here is a brief explanation of the repository contents:



- **src/**: Contains the Python source code for the PCAP extractor

- **README.md**: Contains an overview and usage instructions for the project

- **LICENSE**: Contains license information for the repository

- **data/**: Contains example output/input



---



For more projects related to cybersecurity, network analysis, and machine learning, please visit my [GitHub Page](https://github.com/LeoMartinezTAMUK).







