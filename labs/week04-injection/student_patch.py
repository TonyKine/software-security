"""Student task: bounded injection defenses."""

import ipaddress


def authenticate(connection, username: str, password: str):
    return connection.execute(
        "SELECT id, username FROM users WHERE username = ? AND password = ?",
        (username, password)
    ).fetchone()


def ping_argv(host: str) -> list[str]:
    try:
        address = ipaddress.IPv4Address(host)
    except (ValueError, ipaddress.AddressValueError):
        raise ValueError("Invalid IPv4 address")
    return ["ping", "-c", "1", str(address)]
