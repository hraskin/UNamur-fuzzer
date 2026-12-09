import subprocess

TIMEOUT = 5

def call_cmd(tree, cmd):
    """
    Call a command with the given tree as input.
    Uses a timeout to avoid hanging.

    :param tree: input tree to call the command with
    :param cmd: command to execute
    :return: A tuple of (stdout, returncode, stderr)
    """
    try:
        r = subprocess.run(cmd, input=str(tree), text=True, capture_output=True, timeout=TIMEOUT)
        return r.stdout, r.returncode, r.stderr
    except subprocess.TimeoutExpired:
        return "", -1, "timeout"