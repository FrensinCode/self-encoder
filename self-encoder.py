self_encoder = open('self-encoder.py')

self_file = self_encoder.read()
self_encode_32 = self_file.encode('utf-32')
self_encode_16 = self_file.encode('utf-16')
self_encode_8 = self_file.encode('utf-8')

print("Encoded: ")
print(f"    utf-8: {self_encode_8}")
print(f"    utf-16: {self_encode_16}")
print(f"    utf-32: {self_encode_32}")
print(f"Original: \n{self_file}")