from mythic_container.C2ProfileBase import *
from pathlib import Path
import os


class TCP_CONNECT(C2Profile):
    name = "tcp_connect"
    description = (
        "TCP peer-to-peer transport — child agent connects out to the parent agent's "
        "listener. The parent agent issues `link tcp_connect` to open a TCP server; "
        "the child payload is built with the parent's IP and port and connects to it."
    )
    author = "@vananti"
    is_p2p = True
    is_server_routed = True
    semver = "0.1.0"
    server_binary_path = Path(os.path.join(".", "tcp_connect", "c2_code"))
    server_folder_path = Path(os.path.join(".", "tcp_connect", "c2_code"))
    parameters = [
        C2ProfileParameter(
            name="parent_ip",
            description="IP address of the parent agent's P2P TCP listener",
            default_value="",
            required=True,
        ),
        C2ProfileParameter(
            name="parent_port",
            description="TCP port of the parent agent's P2P TCP listener",
            default_value="5000",
            verifier_regex=r"^[0-9]+$",
            required=True,
        ),
        C2ProfileParameter(
            name="killdate",
            description="Kill Date",
            parameter_type=ParameterType.Date,
            default_value=365,
            required=False,
        ),
        C2ProfileParameter(
            name="encrypted_exchange_check",
            description="Perform Key Exchange",
            parameter_type=ParameterType.Boolean,
            default_value=True,
            required=False,
        ),
        C2ProfileParameter(
            name="AESPSK",
            description="Encryption key",
            default_value="aes256_hmac",
            parameter_type=ParameterType.ChooseOne,
            choices=["aes256_hmac", "none"],
            required=False,
            crypto_type=True,
        ),
        C2ProfileParameter(
            name="callback_interval",
            description="Seconds between get_tasking polls",
            default_value="5",
            verifier_regex=r"^[0-9]+$",
            required=False,
        ),
        C2ProfileParameter(
            name="callback_jitter",
            description="Jitter percentage applied to callback_interval (0–100)",
            default_value="0",
            verifier_regex=r"^[0-9]+$",
            required=False,
        ),
    ]
