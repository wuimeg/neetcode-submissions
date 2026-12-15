# Using lengths header
# 1. Append string lengths (to mark delimiter/end of string positions).
# 2. Use a separator between string lengths. 
# 3. Mark the end of the header using a delimiter.
class Solution:

    def encode(self, strs: List[str]) -> str:
        # Make header of string lengths
        header = ",".join(str(len(s)) for s in strs)
        # Return header, appended to string joined by nothing
        return header + "#" + "".join(strs)


    def decode(self, s: str) -> List[str]:
        # Read until the end of the header delimiter, and store lengths (separated) in array, as integers.
        header_end = s.index("#")
        header = s[:header_end]

        # EDGE CASE: Handle empty string 
        if header == "": return [] 

        lengths = [int(length) for length in header.split(",")]

        decoded = []
        # Mark start and end of each 'read'
        start = header_end + 1
        # For each length, read number of chars from string and append to decoded message
        for length in lengths:
            end = start + length
            string = s[start:end]
            decoded.append(string)
            # increment start to the beginning of next string
            start = end
        
        return decoded
