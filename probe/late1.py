from nicegui import app, ui


def boom(): raise RuntimeError('late')


ui.label('hi')
app.timer(1.0, boom, once=True)
ui.run(show=False, reload=False)
