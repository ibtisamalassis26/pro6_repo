import asyncio
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from services.detection_service import process_event_detection
from services.log_parser import parse_pfsense_log


class SyslogUDPProtocol(asyncio.DatagramProtocol):
    def datagram_received(self, data: bytes, addr: tuple):
        raw_log = data.decode("utf-8", errors="ignore")
        print(f"--> [UDP RECEIVED] From {addr}: {raw_log.strip()}", flush=True)

        if "filterlog" in raw_log:
            try:
                parsed_data = parse_pfsense_log(raw_log)
                print(f"--> [PARSED DATA]: {parsed_data}", flush=True)

                loop = asyncio.get_running_loop()
                # Run synchronous ML pipeline & DB write in background thread
                loop.run_in_executor(None, process_event_detection, parsed_data)
                print("--> [EXECUTED] Handled event successfully", flush=True)

            except Exception as e:
                print(f"--> [PARSE ERROR]: {str(e)}", flush=True)
        else:
            print("--> [SKIPPED] Payload missing 'filterlog' string", flush=True)


@asynccontextmanager
async def lifespan(app: FastAPI):
    loop = asyncio.get_running_loop()
    
    # Bind directly to 0.0.0.0:5140
    transport, protocol = await loop.create_datagram_endpoint(
        lambda: SyslogUDPProtocol(),
        local_addr=("0.0.0.0", 5140)
    )
    print("--> Syslog UDP Receiver active on 0.0.0.0:5140", flush=True)

    yield

    transport.close()


app = FastAPI(lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)