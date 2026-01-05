# sync/views.py
from rest_framework.views import APIView
from rest_framework.response import Response

class OfflineSyncAPIView(APIView):

    def post(self, request):
        changes = request.data["changes"]

        for change in changes:
            ChangeLog.objects.create(
                client_id=request.headers.get("X-Client-ID"),
                entity_id=change["id"],
                action=change["action"],
                payload=change["data"],
                version=change["version"]
            )

        return Response({"status": "queued"})
