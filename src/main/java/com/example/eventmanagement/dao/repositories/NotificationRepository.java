package com.example.eventmanagement.dao.repositories;

import com.example.eventmanagement.dao.entities.Notification;
import org.springframework.data.jpa.repository.JpaRepository;

public interface NotificationRepository extends JpaRepository<Notification, Long> {
}
