from pycaw.pycaw import AudioUtilities

dev = AudioUtilities.GetSpeakers()
print('repr:', repr(dev))
print('type', type(dev))
try:
    import inspect
    print('members:', inspect.getmembers(dev)[:30])
except Exception as e:
    print('failed to list members: ', e)

print('\nHas Activates?:', hasattr(dev, 'Activate'))
if hasattr(dev, 'Activate'):
    print('Activate callable:', callable(getattr(dev, 'Activate')))
else:
    names = [n for n in dir(dev) if 'activate' in n.lower()]
    print('activate-like names:', names)