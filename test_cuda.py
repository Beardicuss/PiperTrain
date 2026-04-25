import torch

print(f"Torch:  {torch.__version__}")
print(f"CUDA:   {torch.version.cuda}")
try:
    print(f"cuDNN:  {torch.backends.cudnn.version()}")
except:
    print("cuDNN:  N/A")
print(f"GPU:    {torch.cuda.get_device_name(0)}")
props = torch.cuda.get_device_properties(0)
print(f"VRAM:   {round(props.total_memory / 1e9, 1)} GB")

print("\nRunning torch.stft test on GPU...")
try:
    t = torch.randn(2, 16384).cuda()
    r = torch.stft(t, n_fft=1024, return_complex=True)
    print("SUCCESS: torch.stft works on GPU!")
except Exception as e:
    print(f"FAILED on GPU: {e}")
    print("\nTrying on CPU...")
    t = torch.randn(2, 16384)
    r = torch.stft(t, n_fft=1024, return_complex=True)
    print("SUCCESS: torch.stft works on CPU")
