/**
 * Tests for API Client
 */
import { APIClient, APIError } from '../api-client';

// Mock fetch
global.fetch = jest.fn();

describe('APIClient', () => {
  let client: APIClient;

  beforeEach(() => {
    client = new APIClient('http://localhost:8000');
    (global.fetch as jest.Mock).mockClear();
  });

  describe('Token Management', () => {
    it('should set and get token', () => {
      const token = 'test-token-123';
      client.setToken(token);
      expect(localStorage.getItem('auth_token')).toBe(token);
    });

    it('should clear token', () => {
      client.setToken('test-token');
      client.clearToken();
      expect(localStorage.getItem('auth_token')).toBeNull();
    });
  });

  describe('HTTP Methods', () => {
    it('should make GET request', async () => {
      const mockData = { id: 1, name: 'Test' };
      (global.fetch as jest.Mock).mockResolvedValueOnce({
        ok: true,
        json: async () => mockData,
      });

      const result = await client.get('/api/test');
      expect(result).toEqual(mockData);
      expect(global.fetch).toHaveBeenCalledWith(
        'http://localhost:8000/api/test',
        expect.objectContaining({ method: 'GET' })
      );
    });

    it('should make POST request', async () => {
      const mockData = { id: 1 };
      const postData = { name: 'Test' };
      (global.fetch as jest.Mock).mockResolvedValueOnce({
        ok: true,
        json: async () => mockData,
      });

      const result = await client.post('/api/test', postData);
      expect(result).toEqual(mockData);
      expect(global.fetch).toHaveBeenCalledWith(
        'http://localhost:8000/api/test',
        expect.objectContaining({
          method: 'POST',
          body: JSON.stringify(postData),
        })
      );
    });

    it('should handle API errors', async () => {
      (global.fetch as jest.Mock).mockResolvedValueOnce({
        ok: false,
        status: 404,
        json: async () => ({ message: 'Not found' }),
      });

      await expect(client.get('/api/test')).rejects.toThrow(APIError);
    });
  });
});
