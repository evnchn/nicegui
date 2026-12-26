from nicegui import ui


@ui.page('/')
def page(): raise RuntimeError('page')


ui.run(show=False, reload=False)
