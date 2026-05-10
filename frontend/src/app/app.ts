import { Component, computed, inject, signal } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { ButtonModule } from 'primeng/button';
import { InputTextModule } from 'primeng/inputtext';
import { MessageModule } from 'primeng/message';
import { ProgressSpinnerModule } from 'primeng/progressspinner';
import { TagModule } from 'primeng/tag';
import { TextareaModule } from 'primeng/textarea';
import { TooltipModule } from 'primeng/tooltip';

import {
  Confidence,
  CrewStatus,
  EscalationResponse,
  KnowledgeSource,
  MessageResponse,
  Priority,
  SupportApi
} from './support-api';

interface ConversationMessage {
  id: string;
  sender: 'customer' | 'crew';
  text: string;
  status?: CrewStatus;
  confidence?: Confidence;
  priority?: Priority | null;
  sources?: KnowledgeSource[];
  escalation?: EscalationResponse;
}

@Component({
  selector: 'app-root',
  imports: [
    ButtonModule,
    FormsModule,
    InputTextModule,
    MessageModule,
    ProgressSpinnerModule,
    TagModule,
    TextareaModule,
    TooltipModule
  ],
  templateUrl: './app.html',
  styleUrl: './app.css'
})
export class App {
  private readonly supportApi = inject(SupportApi);

  protected draft = '';
  protected customerId = '';
  protected readonly conversationId = signal<string | null>(null);
  protected readonly messages = signal<ConversationMessage[]>([
    {
      id: 'welcome',
      sender: 'crew',
      text: 'Send a customer issue and the Application Crew will analyze it, search approved knowledge when needed, and route escalation cases for human review.',
      status: 'answered',
      confidence: 'unknown',
      sources: []
    }
  ]);
  protected readonly isSending = signal(false);
  protected readonly errorMessage = signal<string | null>(null);

  protected readonly latestCrewMessage = computed(() => {
    return [...this.messages()].reverse().find((message) => message.sender === 'crew');
  });

  protected readonly latestStatus = computed<CrewStatus>(() => {
    return this.latestCrewMessage()?.status ?? 'answered';
  });

  protected readonly latestStatusLabel = computed(() => this.statusLabel(this.latestStatus()));
  protected readonly latestConfidenceLabel = computed(() => {
    const confidence = this.latestCrewMessage()?.confidence ?? 'unknown';
    return this.toTitleCase(confidence);
  });
  protected readonly latestPriorityLabel = computed(() => {
    const priority = this.latestCrewMessage()?.priority ?? 'medium';
    return this.toTitleCase(priority);
  });

  protected readonly canSend = computed(() => {
    return this.draft.trim().length > 0 && !this.isSending();
  });

  protected readonly routeSteps = computed(() => {
    const status = this.latestStatus();
    return [
      { label: 'Analyze inquiry', icon: 'pi pi-search', active: true },
      { label: 'Search knowledge', icon: 'pi pi-book', active: status !== 'error' },
      { label: 'Formulate response', icon: 'pi pi-comments', active: status === 'answered' || status === 'clarification_needed' },
      { label: 'Escalate if needed', icon: 'pi pi-arrow-up-right', active: status === 'escalated' }
    ];
  });

  protected sendMessage(): void {
    const message = this.draft.trim();
    if (!message || this.isSending()) {
      return;
    }

    this.errorMessage.set(null);
    this.isSending.set(true);
    this.draft = '';
    this.appendMessage({
      id: crypto.randomUUID(),
      sender: 'customer',
      text: message
    });

    this.supportApi
      .sendMessage({
        message,
        conversationId: this.conversationId(),
        customerContext: {
          customerId: this.customerId.trim() || null,
          metadata: {}
        }
      })
      .subscribe({
        next: (response) => this.handleCrewResponse(response),
        error: () => {
          this.errorMessage.set('The Application Crew API is unavailable. Confirm the backend is running on port 8000.');
          this.appendMessage({
            id: crypto.randomUUID(),
            sender: 'crew',
            text: 'I could not reach the support workflow. Please try again after the API is available.',
            status: 'error',
            confidence: 'unknown',
            sources: []
          });
          this.isSending.set(false);
        }
      });
  }

  protected resetConversation(): void {
    this.conversationId.set(null);
    this.errorMessage.set(null);
    this.messages.set([
      {
        id: 'welcome',
        sender: 'crew',
        text: 'Conversation reset. Send a customer issue to start a fresh crew run.',
        status: 'answered',
        confidence: 'unknown',
        sources: []
      }
    ]);
  }

  protected handleComposerKeydown(event: KeyboardEvent): void {
    if ((event.metaKey || event.ctrlKey) && event.key === 'Enter') {
      event.preventDefault();
      this.sendMessage();
    }
  }

  protected statusLabel(status: CrewStatus): string {
    const labels: Record<CrewStatus, string> = {
      answered: 'Answered',
      clarification_needed: 'Clarification',
      escalated: 'Escalated',
      error: 'Error'
    };
    return labels[status];
  }

  protected statusSeverity(status: CrewStatus): 'success' | 'info' | 'warn' | 'danger' | 'secondary' | 'contrast' {
    const severity: Record<CrewStatus, 'success' | 'info' | 'warn' | 'danger'> = {
      answered: 'success',
      clarification_needed: 'info',
      escalated: 'warn',
      error: 'danger'
    };
    return severity[status];
  }

  private handleCrewResponse(response: MessageResponse): void {
    this.conversationId.set(response.conversationId);
    this.appendMessage({
      id: crypto.randomUUID(),
      sender: 'crew',
      text: response.response,
      status: response.status,
      confidence: response.confidence,
      priority: response.escalation?.priority ?? null,
      sources: response.sources ?? [],
      escalation: response.escalation
    });
    this.isSending.set(false);
  }

  private appendMessage(message: ConversationMessage): void {
    this.messages.update((messages) => [...messages, message]);
  }

  private toTitleCase(value: string): string {
    return value.slice(0, 1).toUpperCase() + value.slice(1).replace(/_/g, ' ');
  }
}
