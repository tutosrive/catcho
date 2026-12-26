# [catcho](https://deepwiki.com/tutosrive/catcho)

<div style="display: flex; align-items: center; justify-content: center; margin: 10px 0; gap: 10px; max-height: 48px; height: 48px;">
  <a href="https://github.com/sponsors/tutosrive" target="_blank">
  <img src="https://img.shields.io/badge/Sponsor-tutosrive-blue?style=for-the-badge&logo=github" alt="Sponsor me on GitHub">
</a>
  <a href="https://www.buymeacoffee.com/tutosrive">
    <img 
      src="https://img.buymeacoffee.com/button-api/?text=Buy me a coffee&emoji=☕&slug=tutosrive&button_colour=FFDD00&font_colour=000000&font_family=Cookie&outline_colour=000000&coffee_colour=ffffff" 
      style="height: 30px; width: auto; object-fit: contain; border-radius: 6px;" 
      alt="Buy me a coffee button">
  </a>
</div>

<!-- Badges -->
  <div>
<!-- Total downloads -->
    <a href="https://pepy.tech/projects/catcho"><img src="https://static.pepy.tech/badge/catcho" alt="PyPI Downloads"></a>
<!-- Versión actual -->
    <a href="https://pypi.org/project/catcho/"><img alt="PyPI - Version" src="https://img.shields.io/pypi/v/catcho?label=catcho"></a>
<!-- Python versions supported -->
    <a href="https://python.org/"><img alt="PyPI - Python Version" src="https://img.shields.io/pypi/pyversions/catcho"></a> 
<!-- Author -->
    <a href="https://github.com/tutosrive"><img alt="Static Badge" src="https://img.shields.io/badge/tutosrive-Author-brightgreen"></a>
<!-- Licencia -->
    <a href="https://raw.githubusercontent.com/tutosrive/catcho/main/LICENSE"><img alt="GitHub License" src="https://img.shields.io/github/license/tutosrive/catcho"></a>
  </div>

---

```shell
pip install catcho
```

> Catcho with flask (`v0.2.0`)
> ![catcho with flask](https://cdn.jsdelivr.net/gh/tutosrive/images-projects-srm-trg@main/others/catcho/cathcho-v0.2.0.gif)

"**catcho**" is a micro-module to _catch_ any exception and to avoid the `try-except` blocks

## How use?

You should use this micro-module as an Decorator over the functions where you think that will have an exception.

### Auto Catch

Like this, if you don't want to create an special handler and just you want print error to console:

```py
from catcho import auto_catcho

@auto_catcho
def load_user(name: str, *args, **kwargs) -> bool:
    ok = False
    # get_user raise an ArgumentException ... and, catcho handle it automatically
    req = repository.get_user(name)
    if req.status == 200:
        ok = True
    return ok
```

### Manual Catch

Like this, if you want to make your own handler ...

```py
from catcho import manual_catcho

def custom_handler(e: Exception, *args, **kwargs) -> None:
    route.emit('error', e.__str__(), *args, **kwargs)

@manual_catcho(handler=custom_handler)
def load_user(name: str, *args, **kwargs) -> bool:
    ok = False
    # get_user raise an ArgumentException ... and, catcho handle it with you HANDLER
    req = repository.get_user(name)
    if req.status == 200:
        ok = True
    return ok
```

### Using with [Flask](https://flask.palletsprojects.com/en/stable/)

```py
from flask import Flask
from catcho import catcho
app = Flask(__name__)

@catcho.auto_catcho
def appp(a='55',b=2,c=1,d=12):
    testing_catcho # error

@app.route('/<a>/<b>/<c>/<d>/<e>')
@catcho.auto_catcho
def home(a,b,c,d,e=23):
    appp(12,45,d=23)
    1/0 # error
    return 'Test Flask'
```

![catcho with flask](https://cdn.jsdelivr.net/gh/tutosrive/images-projects-srm-trg@main/others/catcho/cathcho-v0.2.0.gif)

### Using with classes

```py
from catcho import auto_catcho, manual_catcho

def body_handler(e, *args):
    print(args)
    print(e)

class Test:
    def __init__(self):
        pass

    @auto_catcho
    def test1(self):
        print('after wrapper call')
        a = 1/0

    @manual_catcho(handler=body_handler)
    def test2(self):
        b = kkkk
```

## Limitations

Use wityh precaution:

1. The custom handler EVER should to be a Body function (out of any class to avoid `self` param)
2. With others decorators

## Versiones:

- `v0.2.0`: Add parcial support to use with Flask decoradtors
- `v0.1.0`: Initial version - `Beta`

If you want know more about, visit:

- [Web pypi.org](https://pypi.org/project/catcho/)
- [Github project](https://github.com/tutosrive/catcho/)
