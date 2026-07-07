import click

@click.group()
def cli():
    pass

@cli.command()
def phase(phase_num, interactive):
    print(f'🔥 Starting interactive coding for Phase {phase_num} - VALERIE pipeline active')