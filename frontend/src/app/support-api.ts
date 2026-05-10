import { HttpClient } from '@angular/common/http';
import { Injectable, inject } from '@angular/core';
import { Observable } from 'rxjs';

export type CrewStatus = 'answered' | 'clarification_needed' | 'escalated' | 'error';
export type Confidence = 'high' | 'medium' | 'low' | 'unknown';
export type Priority = 'low' | 'medium' | 'high' | 'urgent';

export interface CustomerContext {
  customerId: string | null;
  metadata: Record<string, unknown>;
}

export interface MessageRequest {
  message: string;
  conversationId: string | null;
  customerContext: CustomerContext;
}

export interface KnowledgeSource {
  title: string;
  reference: string;
}

export interface EscalationResponse {
  required: boolean;
  reason: string | null;
  priority: Priority | null;
}

export interface MessageResponse {
  conversationId: string;
  response: string;
  status: CrewStatus;
  confidence: Confidence;
  sources: KnowledgeSource[];
  escalation: EscalationResponse;
}

@Injectable({ providedIn: 'root' })
export class SupportApi {
  private readonly http = inject(HttpClient);

  sendMessage(request: MessageRequest): Observable<MessageResponse> {
    return this.http.post<MessageResponse>('/api/messages', request);
  }
}
