/**
 * Tests for WebSocket Client
 */
import { WebSocketClient, WebSocketState } from '../websocket-client';

// Mock WebSocket
class MockWebSocket {
  public readyState = WebSocket.CONNECTING;
  public onopen: (() => void) | null = null;
  public onclose: (() => void) | null = null;
  public onerror: ((error: any) => void) | null = null;
  public onmessage: ((event: { data: string }) => void) | null = null;

  constructor(public url: string) {}

  send(data: string) {}
  close() {
    this.readyState = WebSocket.CLOSED;
    if (this.onclose) this.onclose();
  }
}

global.WebSocket = MockWebSocket as any;

describe('WebSocketClient', () => {
  let client: WebSocketClient;

  beforeEach(() => {
    client = new WebSocketClient('ws://localhost:8000/ws');
  });

  afterEach(() => {
    client.disconnect();
  });

  it('should initialize with DISCONNECTED state', () => {
    expect(client.getState()).toBe(WebSocketState.DISCONNECTED);
  });

  it('should connect to WebSocket server', () => {
    client.connect();
    expect(client.getState()).toBe(WebSocketState.CONNECTING);
  });

  it('should handle state changes', () => {
    const stateHandler = jest.fn();
    client.onStateChange(stateHandler);

    client.connect();
    expect(stateHandler).toHaveBeenCalledWith(WebSocketState.CONNECTING);
  });

  it('should disconnect from WebSocket server', () => {
    client.connect();
    client.disconnect();
    expect(client.getState()).toBe(WebSocketState.DISCONNECTED);
  });
});
